"""Sequential 1-by-1 submission builder for Hackathon 303 (prevents laptop lag & avoids cluster duplicates)."""

from __future__ import annotations

import argparse
import csv
import json
import time
from pathlib import Path
from typing import Any

from dossier_builder import build_dossier
from osint_recon import etld_plus_one, normalize_domain, run_recon
from validate_submission import validate_submission

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_TRIAGE_CSV = ROOT_DIR / "build" / "hasil_links_triage.csv"
DEFAULT_CLUSTER_JSON = ROOT_DIR / "build" / "cluster_map.json"
DEFAULT_LINKS_JSON = ROOT_DIR / "build" / "links.json"


def _build_cluster_lookup(cluster_json: Path) -> dict[str, list[str]]:
    """Map each domain to sibling domains sharing the same favicon/tracker cluster."""
    lookup: dict[str, set[str]] = {}
    if not cluster_json.exists():
        return {}
    cmap = json.loads(cluster_json.read_text(encoding="utf-8"))
    for group_dict in (cmap.get("shared_favicons") or {}, cmap.get("shared_trackers") or {}):
        for members in group_dict.values():
            clean = [normalize_domain(m) for m in members]
            for d in clean:
                lookup.setdefault(d, set()).update(clean)
    return {k: sorted(v) for k, v in lookup.items()}


def _rank_candidates(links_json: Path, triage_csv: Path, cluster_lookup: dict[str, list[str]]) -> list[dict[str, Any]]:
    """Select 1 representative seed domain per cluster, ranked by evidence richness."""
    triage_rows: dict[str, dict[str, str]] = {}
    if triage_csv.exists():
        for row in csv.DictReader(triage_csv.open(encoding="utf-8-sig")):
            triage_rows[row["domain"]] = row

    raw_links = json.loads(links_json.read_text(encoding="utf-8"))
    domains = [normalize_domain(x.get("url") or x.get("domain") or "") for x in raw_links.get("links", [])]

    scored: list[tuple[int, str, dict[str, str]]] = []
    for d in domains:
        row = triage_rows.get(d)
        if not row or row.get("status_situs") != "AKTIF_LAYAK":
            continue
        kws = [x for x in row.get("kata_kunci", "").split("; ") if x]
        trk = [x for x in row.get("trackers", "").split("; ") if x]
        apk = [x for x in row.get("apk_urls", "").split("; ") if x]
        dep = [x for x in row.get("deposit_cues", "").split("; ") if x]
        sibs = cluster_lookup.get(d, [d])
        score = len(kws) + len(trk) * 2 + len(apk) * 3 + len(dep) * 2 + (len(sibs) - 1) * 2 + (1 if row.get("judul") else 0)
        scored.append((score, d, row))

    scored.sort(key=lambda x: -x[0])

    # Deduplicate by cluster siblings so we don't submit multiple domains from the same cluster
    seen_etlds: set[str] = set()
    representatives: list[dict[str, Any]] = []
    for score, dom, row in scored:
        etld = etld_plus_one(dom)
        if etld in seen_etlds:
            continue
        sibs = cluster_lookup.get(dom, [dom])
        for s in sibs:
            seen_etlds.add(etld_plus_one(s))
        representatives.append({"score_hint": score, "domain": dom, "row": row, "siblings": sibs})
    return representatives


def run_sequential(
    links_json: Path,
    triage_csv: Path,
    cluster_json: Path,
    team: str,
    contact: str,
    limit: int,
    with_ai: bool,
    ask_ai: bool,
    only_domains: list[str] | None = None,
) -> None:
    cluster_lookup = _build_cluster_lookup(cluster_json)
    reps = _rank_candidates(links_json, triage_csv, cluster_lookup)

    if only_domains:
        wanted = {normalize_domain(d) for d in only_domains}
        reps = [r for r in reps if r["domain"] in wanted]
    elif limit > 0:
        reps = reps[:limit]

    print(f"Akan memproses {len(reps)} klaster unik secara berurutan (1 per 1, tanpa paralel)...")
    results: list[dict[str, Any]] = []

    for idx, rep in enumerate(reps, start=1):
        dom = rep["domain"]
        row = rep["row"]
        sibs = rep["siblings"]
        print(f"\n================ [{idx}/{len(reps)}] {dom} (hint={rep['score_hint']}) ================")

        extra_paths = ["/link-alternatif", "/alternatif-link", "/rtp", "/deposit"]
        if dom == "kingjr99indo.online":
            extra_paths = ["/page/link-alternatif", "/page/rtp-live-slot-gacor", "/deposit"]

        case_json = run_recon(f"https://{dom}/", extra_paths, with_ai=with_ai, capture_shot=True)
        case_dir = case_json.parent
        data = json.loads(case_json.read_text(encoding="utf-8"))
        if (data.get("site_status") or {}).get("status") != "AKTIF_LAYAK":
            print(f"[SKIP] {dom} tidak aktif saat dicek ulang.")
            continue

        override_path = case_dir / "override.json"
        signals = (data.get("home") or {}).get("signals") or {}
        override_obj: dict[str, Any] = {
            "category_claim": "judol",
            "signal_classes": ["content_tracker_favicon", "apk_dan_infrastruktur"] if (len(sibs) >= 2 or signals.get("apk_urls")) else ["content_tracker"],
            "cluster_domains": sibs if len(sibs) >= 2 else [dom],
            "apk_or_store": bool(signals.get("apk_urls")),
            "apk_urls": signals.get("apk_urls", []),
        }
        if dom == "kingjr99indo.online":
            override_obj.update({
                "signal_classes": ["tracker_ga_pixel", "link_alternatif_dan_apk"],
                "cluster_domains": ["kingjr99indo.online", "kjraja.com", "kjrwin.vip", "kingjr99win.com"],
                "mirror_domains": ["https://kingjr99indo.online/page/link-alternatif", "https://kjraja.com/", "https://jxoaz12345.kjrwin.vip/", "https://kingjr99win.com/"],
                "ads_redirect_hops": ["https://kjraja.com/ -> 302 -> https://jxoaz12345.kjrwin.vip/"],
            })
        elif dom == "airbet88pastijackpot11.xyz":
            override_obj.update({
                "signal_classes": ["tracker_ga_dan_apk", "redirect_dan_infrastruktur"],
                "cluster_domains": ["airbet88pastijackpot11.xyz", "bit2air.com", "linknewshortener-ai88.com"],
                "mirror_domains": ["https://airbet88pastijackpot11.xyz/", "https://bit2air.com/", "https://linknewshortener-ai88.com/"],
            })
        elif dom == "nagatoto88.baby":
            override_obj.update({
                "signal_classes": ["tracker_dan_brand", "mirror_domain"],
                "cluster_domains": ["nagatoto88.baby", "nagatoto88.com", "nagatoto-rank-1.pages.dev"],
                "mirror_domains": ["https://nagatoto88.baby/", "https://nagatoto88.com/", "https://nagatoto-rank-1.pages.dev/"],
            })

        override_path.write_text(json.dumps(override_obj, indent=2, ensure_ascii=False), encoding="utf-8")

        pdf_path, claims_path = build_dossier(
            case_json,
            team=team,
            contact=contact,
            submission_id=f"AUTO-{idx:03d}",
            category="judol",
            override_json=override_path,
        )
        ok = validate_submission(claims_path, pdf_path, ask_ai=ask_ai)
        results.append({"domain": dom, "valid": ok, "folder": str(case_dir)})

        # Brief pause between heavy runs so laptop stays cool and responsive
        if idx < len(reps):
            time.sleep(1.5)

    print("\n=== RINGKASAN BUILD BERURUTAN ===")
    for r in results:
        print(f"- {r['domain']:30s} | valid={r['valid']} | {r['folder']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Sequential 1-by-1 cluster submission builder")
    parser.add_argument("--team", default="Tim Hackathon 303")
    parser.add_argument("--contact", default="ketua@example.com")
    parser.add_argument("--limit", type=int, default=6, help="Jumlah klaster unik yang dibangun (0 = semua klaster unik)")
    parser.add_argument("--domains", nargs="*", help="Filter domain tertentu saja")
    parser.add_argument("--with-ai", action="store_true", help="Gunakan DeepSeek Netra saat recon")
    parser.add_argument("--ask-ai", action="store_true", help="Gunakan DeepSeek Netra saat validasi")
    args = parser.parse_args()
    run_sequential(
        DEFAULT_LINKS_JSON,
        DEFAULT_TRIAGE_CSV,
        DEFAULT_CLUSTER_JSON,
        team=args.team,
        contact=args.contact,
        limit=args.limit,
        with_ai=args.with_ai,
        ask_ai=args.ask_ai,
        only_domains=args.domains,
    )


if __name__ == "__main__":
    main()
