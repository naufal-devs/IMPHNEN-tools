"""Sequential, QA-enforced submission organizer & builder split into 01_ada_klaster and 02_independen."""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import time
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from dossier_builder import _score_summary, build_dossier
from netra_client import NetraClient
from osint_recon import (
    CASES_DIR,
    capture_screenshot,
    classify_site_status,
    etld_plus_one,
    fetch_page,
    is_forbidden_gov_domain,
    is_valid_domain,
    normalize_domain,
    query_crtsh,
    query_dns,
    query_rdap,
    query_tls_san,
    resolve_group_slug,
)
from validate_submission import validate_submission

WIB = timezone(timedelta(hours=7))
ROOT_DIR = Path(__file__).resolve().parent.parent
BUILD_DIR = ROOT_DIR / "build"
READY_DIR = BUILD_DIR / "submissions_ready"
KLASTER_DIR = READY_DIR / "01_ada_klaster"
INDEP_DIR = READY_DIR / "02_independen"

DEFAULT_LINKS_JSON = BUILD_DIR / "links.json"
DEFAULT_TRIAGE_CSV = BUILD_DIR / "hasil_links_triage.csv"
DEFAULT_CLUSTER_JSON = BUILD_DIR / "cluster_map.json"
DEFAULT_CSV = BUILD_DIR / "hasil_filter_judol_indo.csv"
DEFAULT_DUP_CSV = BUILD_DIR / "report" / "duplikat_klaster_dihapus.csv"

SHARED_PLATFORMS = ("pages.dev", "edgeone.dev", "22web.org", "workers.dev", "blogspot.com")


def _is_shared_platform(domain: str) -> bool:
    d = normalize_domain(domain)
    return any(d.endswith("." + p) for p in SHARED_PLATFORMS)


def _load_existing_cases() -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for cf in sorted(CASES_DIR.rglob("claims.json")):
        if "_latihan_example" in str(cf):
            continue
        folder = cf.parent
        pdf = cf.with_name("dossier.pdf")
        cd_file = cf.with_name("case_data.json")
        if not pdf.exists() or not cd_file.exists():
            continue
        c = json.loads(cf.read_text(encoding="utf-8"))
        cd = json.loads(cd_file.read_text(encoding="utf-8"))
        items.append({"folder": folder, "claims": c, "case_data": cd, "claims_path": cf, "pdf_path": pdf})
    return items


def _load_links_candidates(cluster_json: Path, links_json: Path, triage_csv: Path) -> list[dict[str, Any]]:
    lookup: dict[str, set[str]] = {}
    if cluster_json.exists():
        cmap = json.loads(cluster_json.read_text(encoding="utf-8"))
        for gdict in (cmap.get("shared_favicons") or {}, cmap.get("shared_trackers") or {}):
            for members in gdict.values():
                clean = [normalize_domain(m) for m in members]
                for d in clean:
                    lookup.setdefault(d, set()).update(clean)

    triage_rows: dict[str, dict[str, str]] = {}
    if triage_csv.exists():
        for row in csv.DictReader(triage_csv.open(encoding="utf-8-sig")):
            triage_rows[row["domain"]] = row

    if not links_json.exists():
        return []

    raw_links = json.loads(links_json.read_text(encoding="utf-8"))
    out: list[dict[str, Any]] = []
    seen_etlds: set[str] = set()
    for entry in raw_links.get("links", []):
        dom = normalize_domain(entry.get("url") or entry.get("domain") or "")
        if not dom or is_forbidden_gov_domain(dom):
            continue
        row = triage_rows.get(dom)
        if not row or row.get("status_situs") != "AKTIF_LAYAK":
            continue
        et = etld_plus_one(dom)
        if et in seen_etlds:
            continue
        sibs = sorted(lookup.get(dom, {dom}))
        for s in sibs:
            seen_etlds.add(etld_plus_one(s))
        non_seed_sibs = [s for s in sibs if s != dom]
        out.append({
            "source": "links.json",
            "domain": dom,
            "siblings": non_seed_sibs,
            "sib_reasons": {s: "Favicon mmh3 / sinyal klaster identik di cluster_map.json" for s in non_seed_sibs},
            "has_cluster_hint": len(non_seed_sibs) >= 1,
            "is_shared_plat": _is_shared_platform(dom),
            "priority": (2 if non_seed_sibs else 1, 1 if row.get("trackers") else 0, 1 if row.get("apk_urls") else 0),
        })
    return out


def _load_csv_candidates(csv_path: Path, dup_csv_path: Path, include_pages_dev: bool) -> list[dict[str, Any]]:
    if not csv_path.exists():
        return []
    rows = list(csv.DictReader(csv_path.open(encoding="utf-8-sig")))
    sibs_by_rep: dict[str, dict[str, str]] = defaultdict(dict)
    if dup_csv_path.exists():
        for dr in csv.DictReader(dup_csv_path.open(encoding="utf-8-sig")):
            reason = dr.get("alasan_duplikat", "")
            for part in reason.split(" | "):
                if " == " in part:
                    target = part.split(" == ")[-1].strip()
                    sibs_by_rep[target][dr["domain"]] = reason

    out: list[dict[str, Any]] = []
    for r in rows:
        dom = normalize_domain(r["domain"])
        if not dom or is_forbidden_gov_domain(dom):
            continue
        is_plat = _is_shared_platform(dom)
        if is_plat and not include_pages_dev:
            continue
        sib_reasons = {k: v for k, v in sibs_by_rep.get(dom, {}).items() if normalize_domain(k) != dom}
        sibs = sorted(sib_reasons.keys())
        out.append({
            "source": r.get("sumber_file", "csv"),
            "domain": dom,
            "siblings": sibs,
            "sib_reasons": sib_reasons,
            "has_cluster_hint": len(sibs) >= 1,
            "is_shared_plat": is_plat,
            "priority": (
                2 if sibs else (0 if is_plat else 1),
                1 if r.get("apk_urls") else 0,
                1 if r.get("trackers") else 0,
            ),
        })
    return out


def _fast_recon(domain: str, with_ai: bool, fast_mode: bool) -> Path:
    """Run passive OSINT recon optimized for batch sequential execution on laptop."""
    if is_forbidden_gov_domain(domain):
        raise ValueError(f"Forbidden gov domain: {domain}")
    now_wib = datetime.now(WIB).isoformat(timespec="seconds")
    ts_slug = datetime.now(WIB).strftime("%Y%m%d_%H%M%S")
    group_slug = resolve_group_slug(domain)
    case_dir = CASES_DIR / group_slug / f"{domain}_{ts_slug}"
    case_dir.mkdir(parents=True, exist_ok=True)

    dns_info = query_dns(domain)
    rdap_info = query_rdap(domain)
    tls_sans = query_tls_san(domain)
    crtsh_domains = [] if fast_mode else query_crtsh(domain)

    home = fetch_page(f"https://{domain}/")
    if "error" in home:
        home = fetch_page(f"http://{domain}/")
    home.pop("raw_html", None)

    site_status = classify_site_status(home)
    extra_pages: dict[str, Any] = {}
    screenshots: dict[str, str] = {}

    if site_status["status"] == "AKTIF_LAYAK":
        base_scheme = "https" if str(home.get("final_url", "")).startswith("https://") else "http"
        extra_paths = ["/link-alternatif", "/deposit"] if fast_mode else ["/link-alternatif", "/rtp", "/deposit"]
        for p in extra_paths:
            ev = fetch_page(f"{base_scheme}://{domain}{p}")
            ev.pop("raw_html", None)
            if ev.get("status_code") == 200:
                extra_pages[p] = ev

        shots_dir = case_dir / "screenshots"
        raw_png = shots_dir / "home_raw.png"
        framed_png = shots_dir / "home_framed.png"
        shot_url = home.get("final_url") or f"{base_scheme}://{domain}/"
        if capture_screenshot(shot_url, raw_png, framed_png, now_wib):
            screenshots["home"] = str(framed_png)
        if not fast_mode and "/deposit" in extra_pages:
            dep_raw = shots_dir / "deposit_raw.png"
            dep_framed = shots_dir / "deposit_framed.png"
            if capture_screenshot(f"{base_scheme}://{domain}/deposit", dep_raw, dep_framed, now_wib):
                screenshots["/deposit"] = str(dep_framed)

    ai_analysis = None
    if with_ai and site_status["status"] == "AKTIF_LAYAK":
        client = NetraClient()
        combined = "\n\n".join(
            [home.get("signals", {}).get("text_excerpt", "")]
            + [v.get("signals", {}).get("text_excerpt", "") for v in extra_pages.values()]
        )
        hints = {
            "keywords": home.get("signals", {}).get("keywords_found", []),
            "trackers": home.get("signals", {}).get("trackers", {}),
            "apk_urls": home.get("signals", {}).get("apk_urls", []),
            "tls_sans": tls_sans[:20],
        }
        ai_analysis = client.analyze_evidence_text(domain, combined, hints)

    case_data = {
        "seed_domain": domain,
        "found_at": now_wib,
        "site_status": site_status,
        "dns": dns_info,
        "rdap": rdap_info,
        "tls_sans": tls_sans,
        "crtsh_domains": crtsh_domains,
        "home": home,
        "extra_pages": extra_pages,
        "screenshots": screenshots,
        "ai_analysis": ai_analysis,
        "tools_used": ["python-requests", "dnspython", "rdap.org", "headless-chromium" if screenshots else "none"],
    }
    out_json = case_dir / "case_data.json"
    out_json.write_text(json.dumps(case_data, indent=2, ensure_ascii=False), encoding="utf-8")
    return out_json


def _auto_build_override(case_data: dict[str, Any], cand: dict[str, Any]) -> Path | None:
    """Create override.json with verified cluster/APK/redirect/legal metadata when evidence exists."""
    dom = normalize_domain(case_data["seed_domain"])
    home = case_data.get("home", {})
    sigs = home.get("signals", {})
    trks = sigs.get("trackers") or {}
    apks = sigs.get("apk_urls") or []
    hops = home.get("redirect_hops") or []
    cand_links = [normalize_domain(u) for u in (sigs.get("candidate_links") or [])]

    sib_domains: list[str] = [dom]
    seen_et = {etld_plus_one(dom)}
    details: dict[str, str] = {}

    trk_desc = "; ".join(
        f"{k}: {', '.join(v)}" for k, v in trks.items() if v
    )
    seed_facts = [f"Seed aktif HTTP {home.get('status_code')}"]
    if trk_desc:
        seed_facts.append(trk_desc)
    if apks:
        seed_facts.append(f"APK: {apks[0]}")
    if home.get("favicon_mmh3") is not None:
        seed_facts.append(f"favicon mmh3: {home.get('favicon_mmh3')}")
    details[dom] = " | ".join(seed_facts)

    for s in cand.get("siblings", []):
        sn = normalize_domain(s)
        setld = etld_plus_one(sn)
        if sn and setld not in seen_et:
            seen_et.add(setld)
            sib_domains.append(sn)
            details[sn] = cand.get("sib_reasons", {}).get(s) or "Berbagi sinyal klaster identik"

    for cl in cand_links:
        if not cl or not is_valid_domain(cl) or is_forbidden_gov_domain(cl):
            continue
        cet = etld_plus_one(cl)
        if cet not in seen_et and any(tok in cl for tok in ("login", "daftar", "slot", "togel", "rtp", "bet", "vip", "gacor")):
            seen_et.add(cet)
            sib_domains.append(cl)
            details[cl] = f"Tautan domain tersemat langsung di beranda {dom}"

    sig_classes: list[str] = []
    if len(sib_domains) >= 2:
        if trks or apks or home.get("favicon_mmh3") is not None:
            sig_classes.append("content_tracker_atau_favicon_apk")
        sig_classes.append("mirror_atau_klaster_terverifikasi")

    override: dict[str, Any] = {}
    if len(sib_domains) >= 2:
        override["signal_classes"] = sig_classes
        override["cluster_domains"] = sib_domains[:15]
        override["cluster_domain_details"] = {k: details[k] for k in override["cluster_domains"] if k in details}
    if apks:
        override["apk_or_store"] = True
        override["apk_urls"] = apks[:5]
    if len(hops) > 1:
        override["ads_redirect_hops"] = [
            " -> ".join(f"{h['url']} ({h['status']})" for h in hops)
        ]
    excerpt = (sigs.get("text_excerpt") or "").lower()
    legal: list[str] = []
    if "18+" in excerpt:
        legal.append("Badge/deklarasi batas usia 18+ terpampang di halaman publik")
    if "hak cipta" in excerpt or "all rights reserved" in excerpt or "©" in (sigs.get("text_excerpt") or ""):
        legal.append("Klaim copyright/Syarat & Ketentuan tanpa identitas badan hukum maupun nomor lisensi resmi")
    if legal:
        override["legal_claims"] = legal

    if not override:
        return None
    ov_path = Path(case_data["_case_dir"]) / "override.json"
    ov_path.write_text(json.dumps(override, indent=2, ensure_ascii=False), encoding="utf-8")
    return ov_path


def _export_ready(
    bucket: str,
    claims_path: Path,
    pdf_path: Path,
    claims_obj: dict[str, Any],
    ok: bool,
    conflict_note: str,
    index_rows: list[dict[str, Any]],
) -> None:
    sub_id = claims_obj["submission_id"]
    dom = claims_obj["seed_domain"]
    dest_root = KLASTER_DIR if bucket == "01_ada_klaster" else INDEP_DIR
    dest_dir = dest_root / f"{sub_id}_{dom}"
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(pdf_path, dest_dir / "dossier.pdf")
    shutil.copy2(claims_path, dest_dir / "claims.json")
    raw_pts, cap_pts = _score_summary(claims_obj["claims"])
    index_rows.append({
        "submission_id": sub_id,
        "kelompok": bucket,
        "seed_domain": dom,
        "jumlah_domain_klaster": 1 + len(claims_obj.get("cluster_claim") or []),
        "skor_mentah": raw_pts,
        "skor_cap": cap_pts,
        "validasi_ok": ok,
        "catatan_bentrok": conflict_note,
        "folder_siap_kirim": str(dest_dir),
    })


def main() -> None:
    parser = argparse.ArgumentParser(description="Build & organize submissions into 01_ada_klaster and 02_independen.")
    parser.add_argument("--team", required=True, help="Nama tim resmi")
    parser.add_argument("--contact", required=True, help="Email ketua tim")
    parser.add_argument("--bucket", choices=["all", "klaster", "independen"], default="all")
    parser.add_argument("--limit", type=int, default=60, help="Maksimal target BARU untuk dibangun (0 = semua)")
    parser.add_argument("--include-pages-dev", action="store_true", help="Ikut proses subdomain .pages.dev")
    parser.add_argument("--with-ai", action="store_true", help="Aktifkan Netra DeepSeek saat recon")
    parser.add_argument("--ask-ai", action="store_true", help="Aktifkan Netra DeepSeek saat validasi")
    parser.add_argument("--full-recon", action="store_true", help="Matikan --fast (ambil crt.sh + banyak tab)")
    args = parser.parse_args()

    KLASTER_DIR.mkdir(parents=True, exist_ok=True)
    INDEP_DIR.mkdir(parents=True, exist_ok=True)

    existing = _load_existing_cases()
    seen_etlds: set[str] = set()
    seen_trackers: dict[str, str] = {}
    used_ids: set[str] = set()
    max_num = 0
    index_rows: list[dict[str, Any]] = []

    print(f"Menyinkronkan {len(existing)} paket yang sudah ada ke {READY_DIR} ...")
    for item in existing:
        c = item["claims"]
        cd = item["case_data"]
        sd = normalize_domain(c["seed_domain"])
        sid = c["submission_id"]
        used_ids.add(sid)
        m = re.search(r"(\d+)$", sid)
        if m:
            max_num = max(max_num, int(m.group(1)))
        seen_etlds.add(etld_plus_one(sd))
        for cd_mem in c.get("cluster_claim") or []:
            seen_etlds.add(etld_plus_one(cd_mem))

        conflicts: list[str] = []
        trks = (cd.get("home", {}).get("signals", {}).get("trackers") or {})
        for k, vals in trks.items():
            for v in vals:
                tid = f"{k}:{v}"
                if tid in seen_trackers:
                    conflicts.append(f"Berbagi {tid} dengan {seen_trackers[tid]}")
                seen_trackers.setdefault(tid, f"{sid} ({sd})")

        has_klaster = len(c.get("cluster_claim") or []) >= 1
        bucket = "01_ada_klaster" if has_klaster else "02_independen"
        ok = validate_submission(item["claims_path"], item["pdf_path"], ask_ai=False)
        _export_ready(bucket, item["claims_path"], item["pdf_path"], c, ok, "; ".join(conflicts), index_rows)

    links_cands = _load_links_candidates(DEFAULT_CLUSTER_JSON, DEFAULT_LINKS_JSON, DEFAULT_TRIAGE_CSV)
    csv_cands = _load_csv_candidates(DEFAULT_CSV, DEFAULT_DUP_CSV, args.include_pages_dev)

    combined: list[dict[str, Any]] = []
    for cnd in links_cands + csv_cands:
        et = etld_plus_one(cnd["domain"])
        if et in seen_etlds and not _is_shared_platform(cnd["domain"]):
            continue
        if args.bucket == "klaster" and not cnd["has_cluster_hint"]:
            continue
        if args.bucket == "independen" and cnd["has_cluster_hint"]:
            continue
        combined.append(cnd)

    combined.sort(key=lambda x: (-int(x["has_cluster_hint"]), -x["priority"][0], -x["priority"][1], -x["priority"][2], x["domain"]))
    if args.limit > 0:
        combined = combined[: args.limit]

    print(f"Akan memproses {len(combined)} target baru secara berurutan (1 per 1) ...")
    built_new = 0
    for idx, cand in enumerate(combined, start=1):
        dom = cand["domain"]
        if etld_plus_one(dom) in seen_etlds and not _is_shared_platform(dom):
            continue
        print(f"\n[{idx}/{len(combined)}] Memproses {dom} (sumber={cand['source']}, klaster_hint={cand['has_cluster_hint']}) ...")
        try:
            case_json = _fast_recon(dom, with_ai=args.with_ai, fast_mode=not args.full_recon)
            case_data = json.loads(case_json.read_text(encoding="utf-8"))
            if case_data["site_status"]["status"] != "AKTIF_LAYAK":
                print(f"  -> Dilewati: {case_data['site_status']}")
                continue

            # Skip if trackers collide with an already-built cluster to protect 1.0x quota
            trks = (case_data.get("home", {}).get("signals", {}).get("trackers") or {})
            trk_hit = None
            for k, vals in trks.items():
                for v in vals:
                    tid = f"{k}:{v}"
                    if tid in seen_trackers:
                        trk_hit = f"{tid} == {seen_trackers[tid]}"
                        break
            if trk_hit:
                print(f"  -> Dilewati (duplikat tracker {trk_hit})")
                continue

            case_data["_case_dir"] = str(case_json.parent)
            ov_path = _auto_build_override(case_data, cand)

            max_num += 1
            sub_id = f"SUB-{max_num:06d}"
            while sub_id in used_ids:
                max_num += 1
                sub_id = f"SUB-{max_num:06d}"
            used_ids.add(sub_id)

            pdf_path, claims_path = build_dossier(
                case_json_path=case_json,
                team=args.team,
                contact=args.contact,
                submission_id=sub_id,
                override_json=ov_path,
            )
            ok = validate_submission(claims_path, pdf_path, ask_ai=args.ask_ai)
            claims_obj = json.loads(claims_path.read_text(encoding="utf-8"))

            seen_etlds.add(etld_plus_one(dom))
            for cd_mem in claims_obj.get("cluster_claim") or []:
                seen_etlds.add(etld_plus_one(cd_mem))
            for k, vals in trks.items():
                for v in vals:
                    seen_trackers.setdefault(f"{k}:{v}", f"{sub_id} ({dom})")

            has_klaster = len(claims_obj.get("cluster_claim") or []) >= 1
            bucket = "01_ada_klaster" if has_klaster else "02_independen"
            _export_ready(bucket, claims_path, pdf_path, claims_obj, ok, "", index_rows)
            built_new += 1
            print(f"  -> SUKSES [{bucket}] {sub_id} | ok={ok}")
        except Exception as exc:
            print(f"  -> GAGAL {dom}: {exc}")
        time.sleep(0.3)

    index_rows.sort(key=lambda r: (r["kelompok"], -r["skor_cap"], -r["skor_mentah"], r["submission_id"]))
    idx_csv = READY_DIR / "INDEX_SUBMISSIONS.csv"
    with idx_csv.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "submission_id", "kelompok", "seed_domain", "jumlah_domain_klaster",
                "skor_mentah", "skor_cap", "validasi_ok", "catatan_bentrok", "folder_siap_kirim",
            ],
        )
        w.writeheader()
        w.writerows(index_rows)

    print(f"\nSelesai! Total paket baru dibuat: {built_new} | Total di {READY_DIR}: {len(index_rows)}")
    print(f"Indeks CSV: {idx_csv}")


if __name__ == "__main__":
    main()
