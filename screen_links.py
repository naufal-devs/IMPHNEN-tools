"""Sequential, low-CPU screener & cluster mapper for build/links.json (zero browser overhead)."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

import requests

from osint_recon import (
    CASES_DIR,
    USER_AGENT,
    classify_site_status,
    etld_plus_one,
    extract_signals_from_html,
    normalize_domain,
    resolve_group_slug,
    shodan_favicon_hash,
)

WIB = timezone(timedelta(hours=7))
ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_LINKS_JSON = ROOT_DIR / "build" / "links.json"
DEFAULT_OUT_CSV = ROOT_DIR / "build" / "hasil_links_triage.csv"
DEFAULT_CLUSTER_JSON = ROOT_DIR / "build" / "cluster_map.json"
SKIP_DOMAINS = {"test.test.com", "test.com", "localhost"}


def _quick_get(url: str, timeout: int = 8) -> dict[str, Any]:
    """Single sequential read-only HTTP GET with strict timeout."""
    try:
        r = requests.get(url, timeout=timeout, headers={"User-Agent": USER_AGENT}, allow_redirects=True)
        sigs = extract_signals_from_html(r.url, r.text)
        fav_hash = None
        if sigs.get("favicon_url"):
            try:
                fav = requests.get(sigs["favicon_url"], timeout=5, headers={"User-Agent": USER_AGENT})
                if fav.status_code == 200 and fav.content:
                    fav_hash = shodan_favicon_hash(fav.content)
            except Exception:
                pass
        return {
            "requested_url": url,
            "final_url": r.url,
            "status_code": r.status_code,
            "headers": {"server": r.headers.get("Server", ""), "x_powered_by": r.headers.get("x-powered-by", "")},
            "redirect_hops": [{"url": h.url, "status": h.status_code} for h in r.history] + [{"url": r.url, "status": r.status_code}],
            "favicon_mmh3": fav_hash,
            "signals": sigs,
        }
    except Exception as exc:
        return {"requested_url": url, "error": str(exc)}


def _check_public_deposit_hints(base_scheme: str, domain: str) -> dict[str, Any]:
    """Quick passive check on /deposit to spot public bank/QRIS/VA payment cues."""
    url = f"{base_scheme}://{domain}/deposit"
    try:
        r = requests.get(url, timeout=6, headers={"User-Agent": USER_AGENT}, allow_redirects=True)
        if r.status_code != 200:
            return {"status": r.status_code, "has_payment_cues": False, "cues": []}
        sigs = extract_signals_from_html(r.url, r.text)
        txt = sigs.get("text_excerpt", "").lower()
        cues = sorted({
            tok for tok in ("bca", "bri", "bni", "mandiri", "qris", "dana", "ovo", "gopay", "virtual account", "rekening")
            if re.search(rf"\b{re.escape(tok)}\b", txt)
        })
        has_acct_num = bool(re.search(r"\b\d{10,16}\b", sigs.get("text_excerpt", "")))
        return {
            "status": 200,
            "has_payment_cues": len(cues) >= 2 and ("rekening" in cues or has_acct_num or bool(sigs.get("nmid_candidates"))),
            "cues": cues,
            "nmid": sigs.get("nmid_candidates", []),
            "has_long_digits": has_acct_num,
        }
    except Exception:
        return {"status": "ERR", "has_payment_cues": False, "cues": []}


def screen_all(links_json: Path, out_csv: Path, cluster_json: Path) -> None:
    raw = json.loads(links_json.read_text(encoding="utf-8"))
    entries = raw.get("links", []) if isinstance(raw, dict) else raw

    seen_domains: set[str] = set()
    rows: list[dict[str, Any]] = []
    tracker_clusters: dict[str, list[str]] = defaultdict(list)
    favicon_clusters: dict[str, list[str]] = defaultdict(list)

    fieldnames = [
        "no", "domain", "etld1", "url_awal", "url_akhir", "status_situs", "alasan",
        "http_status", "judul", "favicon_mmh3", "trackers", "kata_kunci",
        "apk_urls", "deposit_200", "deposit_cues", "folder_triage",
    ]

    total = len(entries)
    for idx, item in enumerate(entries, start=1):
        raw_url = str(item.get("url") or item.get("domain") or "").strip()
        domain = normalize_domain(raw_url)
        if not domain or domain in SKIP_DOMAINS or domain in seen_domains:
            continue
        seen_domains.add(domain)

        print(f"[{idx}/{total}] Checking {domain} ...", flush=True)
        home = _quick_get(f"https://{domain}/", timeout=8)
        scheme = "https"
        if "error" in home:
            home = _quick_get(f"http://{domain}/", timeout=8)
            scheme = "http"

        st = classify_site_status(home)
        sigs = home.get("signals") or {}
        trackers = sigs.get("trackers") or {}
        tracker_flat = sorted(set(
            trackers.get("google_analytics", [])
            + trackers.get("google_tag_manager", [])
            + trackers.get("google_adsense", [])
            + trackers.get("meta_pixel", [])
        ))

        dep_info: dict[str, Any] = {"status": "-", "has_payment_cues": False, "cues": []}
        triage_folder = ""

        if st["status"] == "AKTIF_LAYAK":
            dep_info = _check_public_deposit_hints(scheme, domain)
            ts = datetime.now(WIB).strftime("%Y%m%d_%H%M%S")
            grp = resolve_group_slug(domain)
            dest = CASES_DIR / grp / f"{domain}_triage_{ts}"
            dest.mkdir(parents=True, exist_ok=True)
            triage_payload = {
                "domain": domain,
                "etld1": etld_plus_one(domain),
                "source_url": raw_url,
                "checked_at": datetime.now(WIB).isoformat(timespec="seconds"),
                "site_status": st,
                "home": home,
                "deposit_check": dep_info,
            }
            (dest / "triage.json").write_text(json.dumps(triage_payload, indent=2, ensure_ascii=False), encoding="utf-8")
            triage_folder = str(dest)

            for t in tracker_flat:
                tracker_clusters[t].append(domain)
            if home.get("favicon_mmh3") is not None:
                favicon_clusters[str(home["favicon_mmh3"])].append(domain)

            print(f"  -> AKTIF_LAYAK | title={sigs.get('title', '')[:45]!r} | trackers={tracker_flat} | dep={dep_info['status']}", flush=True)
        else:
            print(f"  -> {st['status']} ({st['reason']})", flush=True)

        rows.append({
            "no": len(rows) + 1,
            "domain": domain,
            "etld1": etld_plus_one(domain),
            "url_awal": raw_url,
            "url_akhir": home.get("final_url", ""),
            "status_situs": st["status"],
            "alasan": st["reason"],
            "http_status": home.get("status_code", "ERR"),
            "judul": sigs.get("title", ""),
            "favicon_mmh3": home.get("favicon_mmh3") if home.get("favicon_mmh3") is not None else "",
            "trackers": "; ".join(tracker_flat),
            "kata_kunci": "; ".join(sigs.get("keywords_found", [])),
            "apk_urls": "; ".join(sigs.get("apk_urls", [])),
            "deposit_200": dep_info["status"],
            "deposit_cues": "; ".join(dep_info.get("cues", [])),
            "folder_triage": triage_folder,
        })

        # Flush CSV incrementally after every domain so nothing is lost
        with out_csv.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(rows)

    cluster_summary = {
        "generated_at": datetime.now(WIB).isoformat(timespec="seconds"),
        "total_checked": len(rows),
        "aktif_layak": sum(1 for r in rows if r["status_situs"] == "AKTIF_LAYAK"),
        "diblokir": sum(1 for r in rows if r["status_situs"] == "DIBLOKIR"),
        "mati_error": sum(1 for r in rows if r["status_situs"] == "MATI_ERROR"),
        "parkir": sum(1 for r in rows if r["status_situs"] == "PARKIR"),
        "shared_trackers": {k: sorted(set(v)) for k, v in tracker_clusters.items() if len(set(v)) >= 2},
        "shared_favicons": {k: sorted(set(v)) for k, v in favicon_clusters.items() if len(set(v)) >= 2},
    }
    cluster_json.write_text(json.dumps(cluster_summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== SELESAI TRIAGE BERUNTUN ===")
    print(json.dumps({k: v for k, v in cluster_summary.items() if k in ("total_checked", "aktif_layak", "diblokir", "mati_error", "parkir")}, indent=2))
    print(f"CSV lengkap : {out_csv}")
    print(f"Peta klaster: {cluster_json}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Sequential lag-free screener for build/links.json")
    parser.add_argument("--input", type=Path, default=DEFAULT_LINKS_JSON)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUT_CSV)
    parser.add_argument("--clusters", type=Path, default=DEFAULT_CLUSTER_JSON)
    args = parser.parse_args()
    screen_all(args.input, args.output, args.clusters)


if __name__ == "__main__":
    main()
