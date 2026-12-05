"""Deterministic Lampiran C submission validator + optional Netra DeepSeek pre-audit review."""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

from pypdf import PdfReader

from constants import (
    CAP_PER_CLUSTER,
    ITEM_CATALOG,
    MAX_CLAIMS_BYTES,
    MAX_CLAIMS_ITEMS,
    MAX_PDF_BYTES,
    NETRA_MODEL,
    VALID_CATEGORIES,
)
from netra_client import DEFAULT_LOG_PATH, NetraClient
from osint_recon import BLOCKPAGE_MARKERS, PARKED_MARKERS, etld_plus_one as _etld_plus_one, is_forbidden_gov_domain

WIB = timezone(timedelta(hours=7))


def validate_submission(claims_path: Path, pdf_path: Path, ask_ai: bool = False) -> bool:
    """Validate claims.json and dossier.pdf against Handbook Sections 5, 6, 9, and Lampiran A/C."""
    errors: list[str] = []
    warnings: list[str] = []

    if not claims_path.exists():
        print(f"[FAIL] File claims.json tidak ditemukan: {claims_path}")
        return False
    if not pdf_path.exists():
        print(f"[FAIL] File PDF tidak ditemukan: {pdf_path}")
        return False

    claims_bytes = claims_path.stat().st_size
    if claims_bytes > MAX_CLAIMS_BYTES:
        errors.append(f"Ukuran claims.json {claims_bytes} bytes melebihi batas 64 KB.")
    claims_data = json.loads(claims_path.read_text(encoding="utf-8"))

    # 1. seed_domain normalization & government domain ban (.go.id / .mil.id)
    seed = str(claims_data.get("seed_domain", ""))
    if not seed or seed != seed.lower() or "://" in seed or "/" in seed or ":" in seed or seed.startswith("www."):
        errors.append(f"seed_domain tidak valid/belum dinormalisasi: {seed!r}")
    if is_forbidden_gov_domain(seed):
        errors.append(f"[LARANGAN KERAS] Dilarang menyentuh/melaporkan situs pemerintah (.go.id / .mil.id): {seed}")

    # 2. category_claim
    cat = claims_data.get("category_claim")
    if cat not in VALID_CATEGORIES:
        errors.append(f"category_claim harus salah satu dari {VALID_CATEGORIES}, dapat: {cat!r}")

    # 3. found_at ISO 8601 with tz and <= 24h old
    found_at_raw = str(claims_data.get("found_at", ""))
    try:
        dt = datetime.fromisoformat(found_at_raw)
        if dt.tzinfo is None:
            errors.append("found_at harus menyertakan zona waktu (misal +07:00).")
        else:
            age_hours = (datetime.now(WIB) - dt.astimezone(WIB)).total_seconds() / 3600.0
            if age_hours > 24:
                errors.append(f"found_at sudah lewat 24 jam ({age_hours:.1f} jam lalu).")
            elif age_hours < -0.1:
                errors.append("found_at berada di masa depan.")
    except ValueError:
        errors.append(f"Format found_at bukan ISO 8601 valid: {found_at_raw!r}")

    # 4. ai_used & local Netra call log check
    ai_used = claims_data.get("ai_used") or []
    ai_joined = " ".join(str(x).lower() for x in ai_used)
    if "deepseek" not in ai_joined or "netra" not in ai_joined:
        errors.append(f"ai_used wajib menyebut '{NETRA_MODEL}' via api.netra.sh.")
    if not DEFAULT_LOG_PATH.exists():
        warnings.append(
            "Belum ada log panggilan Netra lokal (logs/netra_usage.jsonl). "
            "Pastikan jalankan --with-ai / --ask-ai pakai API key Netra saat hari-H agar tercatat di dashboard imphnen!"
        )

    # 5. PDF size & text layer
    pdf_size = pdf_path.stat().st_size
    if pdf_size > MAX_PDF_BYTES:
        errors.append(f"Ukuran PDF {pdf_size / (1024*1024):.2f} MB melebihi batas 25 MB.")

    reader = PdfReader(str(pdf_path))
    num_pages = len(reader.pages)
    page_texts: dict[int, str] = {}
    empty_pages: list[int] = []
    for idx, page in enumerate(reader.pages, start=1):
        txt = (page.extract_text() or "").strip()
        page_texts[idx] = txt
        if not txt:
            empty_pages.append(idx)
    if len(empty_pages) == num_pages:
        errors.append("PDF tidak memiliki text layer (terdeteksi gambar murni).")
    elif empty_pages:
        errors.append(f"Halaman PDF tanpa text layer (gambar kosong): {empty_pages}")

    # 6. Claims catalog & tiered scoring rules
    raw_claims = claims_data.get("claims") or []
    if not raw_claims:
        errors.append("Array claims kosong.")
    elif len(raw_claims) > MAX_CLAIMS_ITEMS:
        errors.append(f"Jumlah item klaim ({len(raw_claims)}) melebihi batas 40 item.")

    seen_codes: set[str] = set()
    has_auto = False
    has_pt1_4 = False
    non_act_pts = 0
    best_act_pts = 0
    juri_items: list[str] = []
    pt5_items: list[str] = []

    for c in raw_claims:
        code = c.get("item_code", "")
        pg = c.get("evidence_page")
        if code not in ITEM_CATALOG:
            errors.append(f"item_code tidak dikenali: {code!r}")
            continue
        if code in seen_codes:
            errors.append(f"item_code duplikat: {code}")
        seen_codes.add(code)

        meta = ITEM_CATALOG[code]
        pts = int(meta["points"])
        vclass = str(meta["class"])
        if vclass == "AUTO":
            has_auto = True
        if 1 <= pts <= 4:
            has_pt1_4 = True
        if vclass == "JURI":
            juri_items.append(code)
        if pts == 5:
            pt5_items.append(code)
        if meta.get("requires_ref") and not c.get("ref_id"):
            errors.append(f"{code} wajib menyertakan field ref_id (nomor tiket/aduan).")

        if meta["group"] == "action":
            best_act_pts = max(best_act_pts, pts)
        else:
            non_act_pts += pts

        if not isinstance(pg, int) or pg < 1 or pg > num_pages:
            errors.append(f"{code}: evidence_page={pg} di luar jumlah halaman PDF (1..{num_pages}).")
        else:
            ptxt = page_texts.get(pg, "")
            pdf_pg = reader.pages[pg - 1]
            pimgs = len(pdf_pg.images) if hasattr(pdf_pg, "images") else 0
            if pimgs == 0:
                errors.append(
                    f"{code} menunjuk Hal. {pg}, tetapi halaman tsb tidak memuat screenshot/gambar "
                    "(aturan panitia: bukti wajib bergambar)."
                )
            if code == "ADS_REDIRECT" and "->" not in ptxt and "301" not in ptxt and "302" not in ptxt:
                errors.append(f"ADS_REDIRECT menunjuk Hal. {pg}, tetapi halaman tsb tidak memuat rantai redirect nyata.")
            if code == "ADS_STORE" and ".apk" not in ptxt.lower() and "play.google.com" not in ptxt.lower() and "playstore" not in ptxt.lower():
                errors.append(f"ADS_STORE menunjuk Hal. {pg}, tetapi halaman tsb tidak memuat tautan .apk/Play Store.")
            if code.startswith("KLASTER_") and "Nilai Bukti Konkret" not in ptxt:
                errors.append(f"{code} menunjuk Hal. {pg}, tetapi tabel belum menampilkan kolom 'Nilai Bukti Konkret'.")

    if juri_items and not has_auto:
        errors.append(f"Item JURI ({juri_items}) tidak dinilai karena belum ada minimal 1 item berlabel AUTO.")
    if pt5_items and not has_pt1_4:
        errors.append(f"Item poin 5 ({pt5_items}) tidak sah karena belum ada minimal 1 item poin 1-4.")

    # 7. Subdomain anti-farming check
    cluster_claim = [str(d).lower() for d in (claims_data.get("cluster_claim") or [])]
    etlds = [_etld_plus_one(d) for d in cluster_claim]
    if len(etlds) != len(set(etlds)):
        warnings.append("Ada beberapa subdomain dengan eTLD+1 sama di cluster_claim (aturan anti-farming hanya hitung 1).")

    # 8. Sensitive NIK & blockpage/parked check in PDF text (Rule 9.1 #6)
    full_pdf_text = "\n".join(page_texts.values())
    lower_pdf = full_pdf_text.lower()
    for marker in BLOCKPAGE_MARKERS + PARKED_MARKERS:
        if marker in lower_pdf:
            errors.append(f"[BAHAYA DQ] Dossier mengandung indikasi situs diblokir/parkir ({marker!r}) — dilarang submit (Pasal 9.1 #6)!")
            break
    if re.search(r"\bNIK\b\s*[:=]?\s*\d{16}\b", full_pdf_text, re.IGNORECASE):
        warnings.append("Terdeteksi pola NIK 16 digit di teks PDF — pastikan bukan data pribadi korban yang dilarang.")

    raw_total = non_act_pts + best_act_pts
    capped_total = min(raw_total, CAP_PER_CLUSTER)

    print("=== HASIL VALIDASI DETERMINISTIK (HANDBOOK v1.0) ===")
    print(f"Seed Domain  : {seed}")
    print(f"PDF Pages    : {num_pages} halaman ({pdf_size / 1024:.1f} KB)")
    print(f"Skor Estimasi: {raw_total} mentah -> {capped_total}/{CAP_PER_CLUSTER} setelah cap klaster")
    if warnings:
        print("\n[PERINGATAN]")
        for w in warnings:
            print(f"  - {w}")
    if errors:
        print("\n[ERROR - WAJIB DIPERBAIKI]")
        for e in errors:
            print(f"  - {e}")
    else:
        print("\n[OK] Seluruh pemeriksaan deterministik Lampiran C LULUS.")

    if ask_ai:
        print("\nMengirim dossier & claims.json ke DeepSeek Uncensored via Netra untuk tinjauan pra-audit...")
        client = NetraClient()
        review = client.pre_audit_review(claims_data, full_pdf_text)
        report_path = pdf_path.parent / "ai_validation_report.md"
        report_content = (
            f"# Tinjauan Pra-Audit oleh {review['model']}\n"
            f"Waktu: {review['timestamp']} WIB\n\n"
            f"{review['content']}\n"
        )
        report_path.write_text(report_content, encoding="utf-8")
        print(f"Laporan tinjauan AI Netra tersimpan di: {report_path}")

    return len(errors) == 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate Hackathon 303 submission + optional Netra AI review")
    parser.add_argument("claims_json", type=Path, help="Path ke claims.json")
    parser.add_argument("dossier_pdf", type=Path, help="Path ke dossier.pdf")
    parser.add_argument("--ask-ai", action="store_true", help="Kirim ke DeepSeek Netra untuk tinjauan pra-audit")
    args = parser.parse_args()
    ok = validate_submission(args.claims_json, args.dossier_pdf, ask_ai=args.ask_ai)
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
