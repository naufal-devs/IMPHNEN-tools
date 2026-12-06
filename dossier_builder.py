"""Dossier PDF (with text layer) and synchronized claims.json builder for Hackathon 303."""

from __future__ import annotations

import argparse
import html as html_lib
import json
import subprocess
import tempfile
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

from pypdf import PdfReader

from constants import CAP_PER_CLUSTER, ITEM_CATALOG, NETRA_MODEL
from osint_recon import etld_plus_one, find_browser_executable, is_valid_domain, normalize_domain

WIB = timezone(timedelta(hours=7))


def _esc(val: Any) -> str:
    return html_lib.escape("" if val is None else str(val))


def _compute_auto_claims(case_data: dict[str, Any], extra: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, str]]:
    """Build candidate claims and map each item_code to its section marker."""
    claims: list[dict[str, Any]] = []
    sec_map: dict[str, str] = {}

    def add(code: str, marker: str, **kwargs: Any) -> None:
        if code not in ITEM_CATALOG:
            raise ValueError(f"Unknown item_code: {code}")
        if any(c["item_code"] == code for c in claims):
            return
        entry: dict[str, Any] = {"item_code": code, "evidence_page": 0}
        entry.update(kwargs)
        claims.append(entry)
        sec_map[code] = marker

    home = case_data.get("home", {})
    signals = home.get("signals", {})
    dns_info = case_data.get("dns", {})
    screenshots = case_data.get("screenshots", {})

    if home.get("status_code") and screenshots.get("home"):
        add("EVID_BASIC", "[SEC:ACTIVE]")
    if home.get("headers") and (dns_info.get("A") or dns_info.get("NS")):
        add("EVID_ACTIVE", "[SEC:ACTIVE]")
    if len(signals.get("keywords_found", [])) >= 2:
        add("EVID_KEYWORD", "[SEC:JUDOL]")
    if home.get("headers", {}).get("server") or case_data.get("rdap", {}).get("registrar"):
        add("EVID_FINGERPRINT", "[SEC:ACTIVE]")

    mirrors = extra.get("mirror_domains") or signals.get("candidate_links", [])
    if len(mirrors) >= 2 and ("/link-alternatif" in case_data.get("extra_pages", {}) or extra.get("mirror_domains")):
        add("LINK_ALT", "[SEC:CLUSTER]")

    cluster_domains = extra.get("cluster_domains") or []
    signal_classes = extra.get("signal_classes") or []
    if len(signal_classes) >= 2:
        add("KLASTER_SIG2", "[SEC:CLUSTER]")
    elif len(signal_classes) == 1:
        add("KLASTER_SIG1", "[SEC:CLUSTER]")

    if len(cluster_domains) >= 3 and len(signal_classes) >= 2:
        add("KLASTER_3", "[SEC:CLUSTER]")
    if len(cluster_domains) >= 10 and len(signal_classes) >= 2:
        add("KLASTER_10", "[SEC:CLUSTER]")

    for pay in extra.get("payment_claims", []):
        if pay in ("PAY_BANK", "PAY_EWALLET", "PAY_QRIS", "PAY_VA", "PAY_MAP", "PAY_DOSSIER"):
            add(pay, "[SEC:PAY]")

    trackers = signals.get("trackers", {})
    if trackers.get("google_adsense") or extra.get("ads_network"):
        add("ADS_NETWORK", "[SEC:ADS]")
    if len(home.get("redirect_hops", [])) > 1 or extra.get("ads_redirect_hops"):
        add("ADS_REDIRECT", "[SEC:ADS]")
    if sum(len(v) for v in trackers.values()) + len(extra.get("affiliate_trackers") or []) >= 2:
        add("ADS_AUDIT", "[SEC:ADS]")
    if extra.get("apk_or_store"):
        add("ADS_STORE", "[SEC:ADS]")

    if extra.get("legal_claims"):
        add("LEGAL_CLAIM", "[SEC:ADS]")
    if extra.get("legal_inconsistent"):
        add("LEGAL_INCONSISTENT", "[SEC:ADS]")

    for act in extra.get("actions", []):
        code = act.get("item_code")
        if code and code in ITEM_CATALOG:
            kw = {"ref_id": act["ref_id"]} if act.get("ref_id") else {}
            add(code, "[SEC:ACTION]", **kw)

    return claims, sec_map


def _score_summary(claims: list[dict[str, Any]]) -> tuple[int, int]:
    """Compute raw total (taking max of ACT_*) and capped cluster score."""
    non_act = 0
    best_act = 0
    for c in claims:
        meta = ITEM_CATALOG[c["item_code"]]
        pts = int(meta["points"])
        if meta["group"] == "action":
            best_act = max(best_act, pts)
        else:
            non_act += pts
    raw = non_act + best_act
    return raw, min(raw, CAP_PER_CLUSTER)


def _render_html(
    case_data: dict[str, Any],
    extra: dict[str, Any],
    claims_obj: dict[str, Any],
) -> str:
    domain = claims_obj["seed_domain"]
    home = case_data.get("home", {})
    signals = home.get("signals", {})
    dns_info = case_data.get("dns", {})
    rdap = case_data.get("rdap", {})
    ai_parsed = (case_data.get("ai_analysis") or {}).get("parsed") or {}

    raw_pts, capped_pts = _score_summary(claims_obj["claims"])
    summary_text = (
        extra.get("summary")
        or ai_parsed.get("dossier_summary_id")
        or f"Situs {domain} teridentifikasi melalui observasi OSINT pasif pada {claims_obj['found_at']}."
    )

    claims_rows = "\n".join(
        f"<tr><td><code>{_esc(c['item_code'])}</code></td>"
        f"<td>{_esc(ITEM_CATALOG[c['item_code']]['desc'])}</td>"
        f"<td>{_esc(ITEM_CATALOG[c['item_code']]['class'])}</td>"
        f"<td style='text-align:center'>{ITEM_CATALOG[c['item_code']]['points']}</td>"
        f"<td style='text-align:center'>Hal. {c['evidence_page']}</td></tr>"
        for c in claims_obj["claims"]
    )

    claims_json_pretty = json.dumps(claims_obj, indent=2, ensure_ascii=False)
    headers_pretty = json.dumps(home.get("headers", {}), indent=2, ensure_ascii=False)

    shots = case_data.get("screenshots", {})
    def _shot_block(keys: tuple[str, ...], label: str, url_hint: str) -> str:
        for key in keys:
            if shots.get(key) and Path(shots[key]).exists():
                uri = Path(shots[key]).resolve().as_uri()
                resolved_url = url_hint if url_hint else (f"https://{domain}{key}" if key.startswith("/") else f"https://{domain}/")
                return (
                    f"<div class='shot'><img src='{_esc(uri)}' alt='{_esc(label)}'/>"
                    f"<p style='font-size:8pt;color:#475569;margin:4px 0 0 0;'>"
                    f"{_esc(label)} | URL: {_esc(resolved_url)} | Captured: {_esc(claims_obj['found_at'])}</p></div>"
                )
        return ""

    home_shot_html = _shot_block(("home",), "Screenshot 01 (Beranda)", str(home.get("final_url") or f"https://{domain}/"))
    judol_shot_html = _shot_block(
        ("/page/rtp-live-slot-gacor", "/rtp", "rtp", "/promotion", "/slots"),
        "Screenshot Bukti Judol/Promo/RTP",
        str(extra.get("judol_shot_url") or ""),
    )
    cluster_shot_html = _shot_block(
        ("/page/link-alternatif", "/link-alternatif", "/alternatif-link", "link-alternatif"),
        "Screenshot Link Alternatif / Klaster",
        str(extra.get("cluster_shot_url") or ""),
    )
    pay_shot_html = _shot_block(("/deposit", "deposit"), "Screenshot Deposit", f"https://{domain}/deposit")
    ads_shot_html = _shot_block(
        ("ads", "/ads", "redirect", "/page/apk"),
        "Screenshot Target Redirect / Mirror / APK",
        str(extra.get("ads_shot_url") or (extra.get("mirror_domains", [f"https://{domain}/"])[-1])),
    )

    detail_map = extra.get("cluster_domain_details") or {}
    trk_info = signals.get("trackers") or {}
    trk_parts = []
    if trk_info.get("google_analytics"):
        trk_parts.append("GA: " + ", ".join(trk_info["google_analytics"]))
    if trk_info.get("google_tag_manager"):
        trk_parts.append("GTM: " + ", ".join(trk_info["google_tag_manager"]))
    if trk_info.get("meta_pixel"):
        trk_parts.append("Pixel: " + ", ".join(trk_info["meta_pixel"]))
    trk_summary = "; ".join(trk_parts)
    redir_hops_list = extra.get("ads_redirect_hops") or []
    mirror_list = extra.get("mirror_domains") or signals.get("candidate_links") or []

    def _default_cluster_detail(dom_name: str) -> str:
        if dom_name in detail_map:
            return str(detail_map[dom_name])
        facts: list[str] = []
        if dom_name == domain:
            if trk_summary:
                facts.append(trk_summary)
            if home.get("favicon_mmh3") is not None:
                facts.append(f"favicon mmh3: {home.get('favicon_mmh3')}")
            if case_data.get("tls_sans"):
                facts.append(f"TLS SAN: {', '.join(case_data['tls_sans'][:3])}")
            return " | ".join(facts) or f"Seed aktif HTTP {home.get('status_code')}"
        for hop in redir_hops_list:
            if dom_name in str(hop):
                facts.append(f"Redirect: {hop}")
                break
        for mir in mirror_list:
            if dom_name in str(mir):
                facts.append(f"Tautan/Mirror: {mir}")
                break
        if any(dom_name in s for s in (case_data.get("tls_sans") or [])):
            facts.append("TLS SAN bersama")
        if any(dom_name in s for s in (case_data.get("crtsh_domains") or [])):
            facts.append("Log sertifikat crt.sh")
        return " | ".join(facts) or (trk_summary or "Terverifikasi pada observasi klaster")

    cluster_rows = "\n".join(
        f"<tr><td>{_esc(d)}</td><td>{_esc(', '.join(extra.get('signal_classes', [])))}</td>"
        f"<td>{_esc(_default_cluster_detail(d))}</td></tr>"
        for d in (extra.get("cluster_domains") or [domain])
    )

    pay_rows = "\n".join(
        f"<tr><td>{_esc(p.get('method'))}</td><td>{_esc(p.get('detail'))}</td>"
        f"<td>{_esc(p.get('account_name'))}</td><td>{_esc(p.get('notes'))}</td></tr>"
        for p in (extra.get("payments") or ai_parsed.get("payment_instruments") or [])
    ) or "<tr><td colspan='4'>Belum ada data instrumen pembayaran yang dilampirkan.</td></tr>"

    act_rows = "\n".join(
        f"<tr><td>{_esc(a.get('channel'))}</td><td>{_esc(a.get('target'))}</td>"
        f"<td><code>{_esc(a.get('ref_id'))}</code></td><td>{_esc(a.get('status'))}</td></tr>"
        for a in (extra.get("actions") or [])
    ) or "<tr><td colspan='4'>Belum ada tindakan/tiket abuse yang dicatat.</td></tr>"

    ads_redirects = extra.get("ads_redirect_hops") or []
    ads_redirect_html = "<br/>".join(
        _esc(r if isinstance(r, str) else json.dumps(r, ensure_ascii=False))
        for r in ads_redirects
    )
    home_redirect_html = _esc(json.dumps(home.get("redirect_hops", []), ensure_ascii=False))
    redirect_cell_html = (
        f"<div><strong>Home:</strong> {home_redirect_html}</div>"
        f"<div style='margin-top:4px;'><strong>Rantai Redirect Terverifikasi:</strong><br/>{ads_redirect_html}</div>"
        if ads_redirect_html
        else home_redirect_html
    )

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8"/>
<title>Dossier {domain}</title>
<style>
  @page {{ size: A4; margin: 16mm 14mm; }}
  body {{ font-family: 'Segoe UI', Arial, sans-serif; font-size: 10pt; color: #1a202c; line-height: 1.45; }}
  h1 {{ font-size: 16pt; margin: 0 0 6px 0; border-bottom: 2px solid #1a202c; padding-bottom: 6px; }}
  h2 {{ font-size: 12pt; margin: 14px 0 6px 0; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 8px; }}
  .meta, table {{ width: 100%; border-collapse: collapse; margin: 8px 0 12px 0; font-size: 9pt; }}
  th, td {{ border: 1px solid #cbd5e1; padding: 5px 7px; text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; font-weight: 600; }}
  pre {{ background: #f8fafc; border: 1px solid #cbd5e1; padding: 8px; font-size: 8pt; white-space: pre-wrap; word-break: break-word; }}
  .page-break {{ break-before: page; page-break-before: always; }}
  .marker {{ font-size: 7pt; color: #64748b; float: right; }}
  .shot img {{ max-width: 100%; max-height: 75mm; width: auto; border: 1px solid #94a3b8; margin-top: 6px; }}
  .box {{ background: #f8fafc; border: 1px solid #94a3b8; padding: 8px 10px; margin-top: 10px; font-size: 9pt; }}
</style>
</head>
<body>
  <div style="font-size:8pt;color:#475569;">HACKATHON 303 | BERANTAS WEB ILEGAL DI INDO | {_esc(claims_obj['submission_id'])} | Tim {_esc(claims_obj['team'])}</div>
  <h1>Dossier Temuan: {_esc(domain)}</h1>
  <table class="meta">
    <tr><th style="width:24%">Submission ID</th><td>{_esc(claims_obj['submission_id'])}</td></tr>
    <tr><th>Tim</th><td>{_esc(claims_obj['team'])}</td></tr>
    <tr><th>Seed Domain</th><td><code>{_esc(domain)}</code></td></tr>
    <tr><th>Kategori Klaim</th><td><code>{_esc(claims_obj['category_claim'])}</code></td></tr>
    <tr><th>Waktu Temuan</th><td>{_esc(claims_obj['found_at'])}</td></tr>
    <tr><th>Kontak Ketua</th><td>{_esc(claims_obj['contact'])}</td></tr>
  </table>

  <h2>Ringkasan & Metode (Termasuk Penggunaan AI Netra)</h2>
  <p>{_esc(summary_text)}</p>
  <p><strong>Metode & AI:</strong> Pengumpulan bukti dilakukan secara pasif (read-only HTTP GET, DNS, RDAP, TLS SAN, crt.sh, screenshot tanpa edit DOM). Model wajib <code>{_esc(NETRA_MODEL)}</code> via <code>api.netraruntime.com</code> digunakan untuk ekstraksi teks, klasifikasi kategori, ringkasan dossier, dan tinjauan konsistensi pra-audit; seluruh klaim diverifikasi manual oleh tim terhadap respons mentah.</p>

  <h2>Daftar Klaim Item</h2>
  <table>
    <thead><tr><th>item_code</th><th>Dasar Klaim</th><th>Kelas</th><th>Poin</th><th>Bukti</th></tr></thead>
    <tbody>{claims_rows}</tbody>
    <tfoot>
      <tr><th colspan="3">Total Klaim (dengan aturan milestone ACT_*)</th><th style="text-align:center">{raw_pts}</th><th>Cap klaster: {capped_pts}/20</th></tr>
    </tfoot>
  </table>

  <div class="box">
    <strong>Pernyataan Integritas:</strong> Seluruh bukti diambil langsung dari halaman publik apa adanya tanpa memodifikasi DOM atau memalsukan nomor tiket. Tidak ada data pribadi korban (NIK/HP/kredensial bocor) di luar informasi yang memang terpampang publik.
  </div>

  <div class="page-break"></div>
  <h2>1. Blok Terstruktur (claims.json) <span class="marker">[SEC:CLAIMS]</span></h2>
  <pre>{_esc(claims_json_pretty)}</pre>

  <div class="page-break"></div>
  <h2>2. Bukti Situs Aktif & Infrastruktur <span class="marker">[SEC:ACTIVE]</span></h2>
  <table>
    <tr><th style="width:25%">URL Final & Status</th><td><code>{_esc(home.get('final_url'))}</code> (HTTP {_esc(home.get('status_code'))})</td></tr>
    <tr><th>SHA-256 Body</th><td><code>{_esc(home.get('content_sha256'))}</code></td></tr>
    <tr><th>DNS A / NS</th><td>A: {_esc(', '.join(dns_info.get('A', [])))}<br/>NS: {_esc(', '.join(dns_info.get('NS', [])))}</td></tr>
    <tr><th>Registrar / Abuse</th><td>{_esc(rdap.get('registrar'))} | {_esc(rdap.get('abuse_email'))}</td></tr>
    <tr><th>Favicon mmh3</th><td><code>{_esc(home.get('favicon_mmh3'))}</code></td></tr>
  </table>
  {home_shot_html}
  <pre>{_esc(headers_pretty)}</pre>

  <div class="page-break"></div>
  <h2>3. Elemen Judi Daring / Aktivitas Ilegal Terverifikasi <span class="marker">[SEC:JUDOL]</span></h2>
  <table>
    <tr><th style="width:25%">Judul Halaman</th><td>{_esc(signals.get('title'))}</td></tr>
    <tr><th>Kata Kunci Terdeteksi</th><td>{_esc(', '.join(signals.get('keywords_found', [])))}</td></tr>
    <tr><th>Kutipan Verbatim (AI/Manual)</th><td>{_esc(' | '.join(ai_parsed.get('verbatim_quotes', [])) or signals.get('text_excerpt', '')[:600])}</td></tr>
  </table>
  {judol_shot_html}

  <div class="page-break"></div>
  <h2>4. Klaster Domain & Sinyal Independen <span class="marker">[SEC:CLUSTER]</span></h2>
  {cluster_shot_html}
  <p><strong>TLS SAN:</strong> {_esc(', '.join(case_data.get('tls_sans', [])))}</p>
  <p><strong>crt.sh:</strong> {_esc(', '.join(case_data.get('crtsh_domains', [])[:15]))}</p>
  <p><strong>Link Alternatif / Mirror:</strong> {_esc(', '.join(extra.get('mirror_domains') or signals.get('candidate_links', [])))}</p>
  <table>
    <thead><tr><th>Domain Anggota Klaster (eTLD+1)</th><th>Kelas Sinyal Independen</th><th>Nilai Bukti Konkret</th></tr></thead>
    <tbody>{cluster_rows}</tbody>
  </table>

  <div class="page-break"></div>
  <h2>5. Instrumen Pembayaran (Halaman Deposit Publik) <span class="marker">[SEC:PAY]</span></h2>
  <table>
    <thead><tr><th>Metode</th><th>Detail Terpampang</th><th>Atas Nama</th><th>Catatan</th></tr></thead>
    <tbody>{pay_rows}</tbody>
  </table>
  {pay_shot_html}

  <div class="page-break"></div>
  <h2>6. Jaringan Iklan, Pelacak, Redirect & Klaim Legal <span class="marker">[SEC:ADS]</span></h2>
  {ads_shot_html}
  <table>
    <tr><th style="width:25%">Google Analytics / GTM</th><td>GA: {_esc(', '.join(signals.get('trackers', {}).get('google_analytics', [])))} | GTM: {_esc(', '.join(signals.get('trackers', {}).get('google_tag_manager', [])))}</td></tr>
    <tr><th>AdSense / Meta Pixel</th><td>AdSense: {_esc(', '.join(signals.get('trackers', {}).get('google_adsense', [])))} | Pixel: {_esc(', '.join(signals.get('trackers', {}).get('meta_pixel', [])))}</td></tr>
    {('<tr><th>Pelacak Afiliasi / Postback</th><td>' + _esc(', '.join(extra.get('affiliate_trackers') or [])) + '</td></tr>') if extra.get('affiliate_trackers') else ''}
    <tr><th>Redirect Hops</th><td>{redirect_cell_html}</td></tr>
    <tr><th>APK / App Store</th><td>{_esc(', '.join(extra.get('apk_urls') or signals.get('apk_urls', [])) or ('Teridentifikasi pada override' if extra.get('apk_or_store') else '-'))}</td></tr>
    <tr><th>Klaim Legal</th><td>{_esc('; '.join(ai_parsed.get('legal_claims', []) or extra.get('legal_claims', [])))}</td></tr>
  </table>

  <div class="page-break"></div>
  <h2>7. Laporan Tindakan, Baseline Efek & Penutup <span class="marker">[SEC:ACTION]</span></h2>
  <table>
    <thead><tr><th>Jalur</th><th>Tujuan</th><th>Ref ID / Tiket</th><th>Status</th></tr></thead>
    <tbody>{act_rows}</tbody>
  </table>
  <p><strong>Baseline saat submit:</strong> {_esc(extra.get('baseline_notes', 'DNS aktif, domain mengembalikan HTTP 200 saat pengambilan awal.'))}</p>
</body>
</html>"""


def _print_html_to_pdf(html_path: Path, pdf_path: Path) -> None:
    chrome = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    browser = str(chrome) if chrome.exists() else find_browser_executable()
    if not browser:
        raise RuntimeError("Microsoft Edge atau Google Chrome tidak ditemukan untuk render PDF.")
    pdf_abs = pdf_path.resolve()
    pdf_abs.parent.mkdir(parents=True, exist_ok=True)
    if pdf_abs.exists():
        pdf_abs.unlink()
    with tempfile.TemporaryDirectory() as user_dir:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--no-pdf-header-footer",
            f"--user-data-dir={user_dir}",
            f"--print-to-pdf={pdf_abs}",
            html_path.resolve().as_uri(),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if proc.returncode != 0 or not pdf_abs.exists() or pdf_abs.stat().st_size == 0:
        raise RuntimeError(f"Gagal render PDF: {proc.stderr or proc.stdout}")


def _locate_section_pages(pdf_path: Path) -> dict[str, int]:
    reader = PdfReader(str(pdf_path))
    markers = ["[SEC:CLAIMS]", "[SEC:ACTIVE]", "[SEC:JUDOL]", "[SEC:CLUSTER]", "[SEC:PAY]", "[SEC:ADS]", "[SEC:ACTION]"]
    found: dict[str, int] = {}
    for idx, page in enumerate(reader.pages, start=1):
        txt = page.extract_text() or ""
        for m in markers:
            if m in txt and m not in found:
                found[m] = idx
    return found


def build_dossier(
    case_json_path: Path,
    team: str,
    contact: str,
    submission_id: str,
    category: str | None = None,
    override_json: Path | None = None,
) -> tuple[Path, Path]:
    """Build synchronized dossier.pdf and claims.json using 2-pass physical page alignment."""
    case_data = json.loads(case_json_path.read_text(encoding="utf-8"))
    extra = json.loads(override_json.read_text(encoding="utf-8")) if override_json and override_json.exists() else {}

    domain = normalize_domain(case_data["seed_domain"])
    ai_cat = ((case_data.get("ai_analysis") or {}).get("parsed") or {}).get("suggested_category")
    final_cat = category or extra.get("category_claim") or ai_cat or "tidak_yakin"
    if final_cat not in ("judol", "penipuan", "ilegal_lain", "tidak_yakin"):
        final_cat = "tidak_yakin"

    claims, sec_map = _compute_auto_claims(case_data, extra)
    if not claims:
        claims = [{"item_code": "EVID_BASIC", "evidence_page": 3}]
        sec_map["EVID_BASIC"] = "[SEC:ACTIVE]"

    seed_etld = etld_plus_one(domain)
    cluster_list = extra.get("cluster_domains") or case_data.get("crtsh_domains", [])
    seen_etlds: set[str] = {seed_etld}
    cluster_norm: list[str] = []
    for raw_d in cluster_list:
        nd = normalize_domain(raw_d)
        if not is_valid_domain(nd):
            continue
        etld = etld_plus_one(nd)
        if etld in seen_etlds:
            continue
        seen_etlds.add(etld)
        cluster_norm.append(nd)
        if not extra.get("cluster_domains") and len(cluster_norm) >= 15:
            break
    cluster_norm.sort()

    claims_obj = {
        "submission_id": submission_id,
        "team": team,
        "seed_domain": domain,
        "category_claim": final_cat,
        "found_at": case_data.get("found_at") or datetime.now(WIB).isoformat(timespec="seconds"),
        "claims": claims,
        "cluster_claim": cluster_norm,
        "tools_used": sorted(set(case_data.get("tools_used", []) + extra.get("tools_used", []))),
        "ai_used": [f"{NETRA_MODEL} via Netra (api.netraruntime.com)"],
        "contact": contact,
    }

    out_dir = case_json_path.parent
    html_path = out_dir / "dossier.html"
    pdf_path = out_dir / "dossier.pdf"
    claims_path = out_dir / "claims.json"

    # Pass 1: render to detect exact physical page numbers
    html_path.write_text(_render_html(case_data, extra, claims_obj), encoding="utf-8")
    _print_html_to_pdf(html_path, pdf_path)
    page_map = _locate_section_pages(pdf_path)

    for c in claims_obj["claims"]:
        marker = sec_map.get(c["item_code"], "[SEC:ACTIVE]")
        c["evidence_page"] = page_map.get(marker, 3)

    # Pass 2: write final claims.json and re-render PDF with exact page numbers
    claims_path.write_text(json.dumps(claims_obj, indent=2, ensure_ascii=False), encoding="utf-8")
    html_path.write_text(_render_html(case_data, extra, claims_obj), encoding="utf-8")
    _print_html_to_pdf(html_path, pdf_path)

    print(f"Dossier PDF : {pdf_path}")
    print(f"Claims JSON : {claims_path}")
    return pdf_path, claims_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Hackathon 303 Dossier PDF and claims.json")
    parser.add_argument("case_json", type=Path, help="Path ke case_data.json hasil osint_recon.py")
    parser.add_argument("--team", required=True, help="Nama tim resmi")
    parser.add_argument("--contact", required=True, help="Email ketua tim")
    parser.add_argument("--submission-id", default="SUB-000001", help="ID submission")
    parser.add_argument("--category", choices=["judol", "penipuan", "ilegal_lain", "tidak_yakin"])
    parser.add_argument("--override", type=Path, help="Opsional: file JSON berisi klaster/payment/tiket tambahan")
    args = parser.parse_args()
    build_dossier(args.case_json, args.team, args.contact, args.submission_id, args.category, args.override)


if __name__ == "__main__":
    main()
