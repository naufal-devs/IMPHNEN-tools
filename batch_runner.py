"""Batch Excel/CSV runner for Hackathon 303: recon, blockpage guard, optional PDF build & summary CSV."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

from dossier_builder import _compute_auto_claims, _score_summary, build_dossier
from osint_recon import normalize_domain, run_recon
from validate_submission import validate_submission

TOOLKIT_DIR = Path(__file__).resolve().parent
ROOT_DIR = TOOLKIT_DIR if (TOOLKIT_DIR / "targets.csv").exists() or not (TOOLKIT_DIR.parent / "targets.csv").exists() else TOOLKIT_DIR.parent
DEFAULT_INPUT_CSV = ROOT_DIR / "targets.csv"
DEFAULT_OUTPUT_CSV = ROOT_DIR / "hasil_cek_targets.csv"


def _read_targets(csv_path: Path) -> list[dict[str, str]]:
    if not csv_path.exists():
        raise FileNotFoundError(f"File daftar link tidak ditemukan: {csv_path}")
    rows: list[dict[str, str]] = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            raw_url = (row.get("url") or row.get("domain") or "").strip()
            if not raw_url or raw_url.startswith("#"):
                continue
            rows.append({
                "url": raw_url,
                "kategori": (row.get("kategori") or "").strip() or "tidak_yakin",
                "grup": (row.get("grup") or "").strip(),
                "catatan_tim": (row.get("catatan_tim") or "").strip(),
            })
    return rows


def run_batch(
    input_csv: Path,
    output_csv: Path,
    team: str,
    contact: str,
    with_ai: bool = False,
    build_pdf: bool = False,
    ask_ai: bool = False,
    extra_paths: list[str] | None = None,
) -> list[dict[str, Any]]:
    targets = _read_targets(input_csv)
    if not targets:
        print(f"Tidak ada target di {input_csv}.")
        return []

    paths = extra_paths if extra_paths is not None else ["/link-alternatif", "/rtp", "/deposit"]
    summary_rows: list[dict[str, Any]] = []

    for idx, item in enumerate(targets, start=1):
        raw_url = item["url"]
        domain = normalize_domain(raw_url)
        print(f"\n==================== [{idx}/{len(targets)}] {domain} ====================")
        case_json = run_recon(raw_url, paths, with_ai=with_ai, capture_shot=True, group_name=item.get("grup") or None)
        data = json.loads(case_json.read_text(encoding="utf-8"))

        status_info = data.get("site_status") or {}
        status_code_label = status_info.get("status", "UNKNOWN")
        status_reason = status_info.get("reason", "")
        home = data.get("home") or {}
        signals = home.get("signals") or {}
        trackers = signals.get("trackers") or {}
        tracker_flat = (
            trackers.get("google_analytics", [])
            + trackers.get("google_tag_manager", [])
            + trackers.get("google_adsense", [])
            + trackers.get("meta_pixel", [])
        )

        auto_claims, _ = _compute_auto_claims(data, {})
        _, capped_pts = _score_summary(auto_claims)

        dossier_status = "BELUM_DIBUILD"
        if status_code_label != "AKTIF_LAYAK":
            dossier_status = "DILEWATI_BAHAYA_DQ"
        elif build_pdf:
            pdf_path, claims_path = build_dossier(
                case_json,
                team=team,
                contact=contact,
                submission_id=f"SUB-{idx:03d}",
                category=item["kategori"],
            )
            ok = validate_submission(claims_path, pdf_path, ask_ai=ask_ai)
            dossier_status = "SIAP_SUBMIT" if ok else "PERLU_CEK"

        summary_rows.append({
            "url": raw_url,
            "domain": domain,
            "status_situs": status_code_label,
            "alasan": status_reason,
            "http_status": home.get("status_code", "ERR"),
            "judul_halaman": signals.get("title", ""),
            "estimasi_poin_auto": capped_pts if status_code_label == "AKTIF_LAYAK" else 0,
            "kata_kunci": "; ".join(signals.get("keywords_found", [])),
            "trackers": "; ".join(tracker_flat),
            "apk_ditemukan": "; ".join(signals.get("apk_urls", [])),
            "rdap_abuse_email": (data.get("rdap") or {}).get("abuse_email") or "",
            "status_dossier": dossier_status,
            "folder_hasil": str(case_json.parent),
        })

    fieldnames = list(summary_rows[0].keys())
    with output_csv.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary_rows)

    print(f"\nRingkasan Excel/CSV tersimpan di: {output_csv}")
    return summary_rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Batch OSINT runner dari targets.csv (Excel-compatible)")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT_CSV, help="Path ke targets.csv")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT_CSV, help="Path ke hasil_cek_targets.csv")
    parser.add_argument("--team", default="Tim Hackathon 303", help="Nama tim")
    parser.add_argument("--contact", default="ketua@example.com", help="Email ketua tim")
    parser.add_argument("--with-ai", action="store_true", help="Aktifkan analisis DeepSeek Netra saat recon")
    parser.add_argument("--build", action="store_true", help="Otomatis build dossier.pdf & validasi untuk domain AKTIF_LAYAK")
    parser.add_argument("--ask-ai", action="store_true", help="Aktifkan review pra-audit DeepSeek Netra saat validasi")
    args = parser.parse_args()

    run_batch(
        input_csv=args.input,
        output_csv=args.output,
        team=args.team,
        contact=args.contact,
        with_ai=args.with_ai,
        build_pdf=args.build,
        ask_ai=args.ask_ai,
    )


if __name__ == "__main__":
    main()
