"""Passive OSINT & evidence collector for Hackathon 303 (read-only GET/HEAD & public APIs)."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
import shutil
import socket
import ssl
import struct
import subprocess
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlparse

import dns.resolver
import requests
from bs4 import BeautifulSoup
from PIL import Image, ImageDraw, ImageFont

from netra_client import NetraClient

WIB = timezone(timedelta(hours=7))
TOOLKIT_DIR = Path(__file__).resolve().parent
CASES_DIR = TOOLKIT_DIR / "cases"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def normalize_domain(raw: str) -> str:
    """Normalize input into bare lowercase domain (no scheme, no www., no path, no port)."""
    s = raw.strip().lower()
    if "://" in s:
        s = urlparse(s).netloc
    else:
        s = s.split("/")[0]
    s = s.split(":")[0].strip(".")
    if s.startswith("www."):
        s = s[4:]
    return s


def is_valid_domain(domain: str) -> bool:
    """Return True if string is a syntactically valid DNS hostname."""
    return bool(re.fullmatch(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,24}", domain))


FORBIDDEN_GOV_TLDS = (".go.id", ".mil.id")


def is_forbidden_gov_domain(domain: str) -> bool:
    """Return True if domain belongs to Indonesian government/military (.go.id / .mil.id)."""
    d = normalize_domain(domain)
    return any(d == t.lstrip(".") or d.endswith(t) for t in FORBIDDEN_GOV_TLDS)


def etld_plus_one(domain: str) -> str:
    """Extract registered domain (eTLD+1) for subdomain deduplication."""
    parts = domain.lower().strip(".").split(".")
    if len(parts) <= 2:
        return domain.lower()
    if len(parts) >= 3 and parts[-2] in ("co", "or", "ac", "go", "web", "my", "biz", "sch") and parts[-1] == "id":
        return ".".join(parts[-3:])
    return ".".join(parts[-2:])


def mmh3_hash32(data: bytes, seed: int = 0) -> int:
    """Pure-Python MurmurHash3 32-bit signed int compatible with Shodan favicon hash."""
    length = len(data)
    nblocks = length // 4
    h1 = seed & 0xFFFFFFFF
    c1 = 0xCC9E2D51
    c2 = 0x1B873593

    for i in range(nblocks):
        k1 = struct.unpack_from("<I", data, i * 4)[0]
        k1 = (k1 * c1) & 0xFFFFFFFF
        k1 = ((k1 << 15) | (k1 >> 17)) & 0xFFFFFFFF
        k1 = (k1 * c2) & 0xFFFFFFFF

        h1 ^= k1
        h1 = ((h1 << 13) | (h1 >> 19)) & 0xFFFFFFFF
        h1 = (h1 * 5 + 0xE6546B64) & 0xFFFFFFFF

    tail_index = nblocks * 4
    k1 = 0
    tail_size = length & 3
    if tail_size >= 3:
        k1 ^= data[tail_index + 2] << 16
    if tail_size >= 2:
        k1 ^= data[tail_index + 1] << 8
    if tail_size >= 1:
        k1 ^= data[tail_index]
        k1 = (k1 * c1) & 0xFFFFFFFF
        k1 = ((k1 << 15) | (k1 >> 17)) & 0xFFFFFFFF
        k1 = (k1 * c2) & 0xFFFFFFFF
        h1 ^= k1

    h1 ^= length
    h1 ^= h1 >> 16
    h1 = (h1 * 0x85EBCA6B) & 0xFFFFFFFF
    h1 ^= h1 >> 13
    h1 = (h1 * 0xC2B2AE35) & 0xFFFFFFFF
    h1 ^= h1 >> 16

    if h1 & 0x80000000:
        return h1 - 0x100000000
    return h1


def shodan_favicon_hash(raw_bytes: bytes) -> int:
    """Compute Shodan-style mmh3 hash of base64-encoded favicon (with RFC 2045 newlines)."""
    b64 = base64.encodebytes(raw_bytes)
    return mmh3_hash32(b64)


def query_dns(domain: str) -> dict[str, list[str]]:
    """Query public DNS records for A, AAAA, NS, MX, TXT."""
    records: dict[str, list[str]] = {}
    resolver = dns.resolver.Resolver()
    resolver.timeout = 5
    resolver.lifetime = 8
    for rtype in ("A", "AAAA", "NS", "MX", "TXT"):
        try:
            ans = resolver.resolve(domain, rtype)
            records[rtype] = sorted({r.to_text().strip('"') for r in ans})
        except Exception:
            records[rtype] = []
    return records


def _iana_rdap_base(tld: str) -> str | None:
    try:
        r = requests.get("https://data.iana.org/rdap/dns.json", timeout=10, headers={"User-Agent": USER_AGENT})
        if r.status_code != 200:
            return None
        for tlds, urls in r.json().get("services", []):
            if tld.lower() in [t.lower() for t in tlds] and urls:
                return urls[0].rstrip("/")
    except Exception:
        pass
    return None


def query_rdap(domain: str) -> dict[str, Any]:
    """Query RDAP registration metadata and abuse contact from rdap.org with IANA TLD fallback."""
    info: dict[str, Any] = {"registrar": None, "abuse_email": None, "created": None, "updated": None, "raw_url": f"https://rdap.org/domain/{domain}"}
    try:
        r = requests.get(info["raw_url"], timeout=12, headers={"User-Agent": USER_AGENT})
        if r.status_code != 200:
            tld = domain.rsplit(".", 1)[-1] if "." in domain else ""
            base = _iana_rdap_base(tld) if tld else None
            if base:
                fallback_url = f"{base}/domain/{domain}"
                r2 = requests.get(fallback_url, timeout=12, headers={"User-Agent": USER_AGENT})
                if r2.status_code == 200:
                    r = r2
                    info["raw_url"] = fallback_url
        if r.status_code != 200:
            info["error"] = f"HTTP {r.status_code}"
            return info
        data = r.json()
        for ev in data.get("events", []):
            action = ev.get("eventAction")
            if action == "registration":
                info["created"] = ev.get("eventDate")
            elif action in ("last changed", "last update of RDAP database"):
                info["updated"] = ev.get("eventDate")
        for ent in data.get("entities", []):
            roles = ent.get("roles", [])
            vcard = ent.get("vcardArray", [None, []])[1] if isinstance(ent.get("vcardArray"), list) else []
            if "registrar" in roles:
                for item in vcard:
                    if isinstance(item, list) and item[0] == "fn":
                        info["registrar"] = item[3]
            for sub in ent.get("entities", []) + [ent]:
                sub_roles = sub.get("roles", [])
                sub_vcard = sub.get("vcardArray", [None, []])[1] if isinstance(sub.get("vcardArray"), list) else []
                if "abuse" in sub_roles:
                    for item in sub_vcard:
                        if isinstance(item, list) and item[0] == "email":
                            info["abuse_email"] = item[3]
    except Exception as exc:
        info["error"] = str(exc)
    return info


def query_tls_san(domain: str) -> list[str]:
    """Read live TLS certificate Subject Alternative Names (read-only handshake)."""
    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((domain, 443), timeout=8) as sock:
            with ctx.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                sans = [val for typ, val in cert.get("subjectAltName", []) if typ == "DNS"]
                return sorted(set(sans))
    except Exception:
        return []


def query_crtsh(domain: str, limit: int = 30) -> list[str]:
    """Query crt.sh certificate transparency logs for related domain names."""
    try:
        r = requests.get(
            f"https://crt.sh/?q={domain}&output=json",
            timeout=15,
            headers={"User-Agent": USER_AGENT},
        )
        if r.status_code != 200:
            return []
        names: set[str] = set()
        for row in r.json()[:200]:
            for line in str(row.get("name_value", "")).splitlines():
                cleaned = line.strip().lower().lstrip("*.")
                if is_valid_domain(cleaned):
                    names.add(cleaned)
        return sorted(names)[:limit]
    except Exception:
        return []


def extract_signals_from_html(base_url: str, html: str) -> dict[str, Any]:
    """Extract trackers, ad IDs, keywords, payment cues, and mirror links from HTML."""
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(" ", strip=True)

    ga_ids = sorted(set(re.findall(r"\b(?:G|GT)-[A-Z0-9]{6,14}\b|\bUA-\d{4,10}-\d{1,4}\b", html)))
    gtm_ids = sorted(set(re.findall(r"\bGTM-[A-Z0-9]{4,12}\b", html)))
    adsense_ids = sorted(set(re.findall(r"\bca-pub-\d{10,20}\b", html)))
    meta_pixels = sorted(set(re.findall(r"fbq\(\s*['\"]init['\"]\s*,\s*['\"](\d{10,20})['\"]", html)))
    nmid_ids = sorted(set(re.findall(r"\bID\d{12,18}\b", text)))
    apk_urls = sorted(set(re.findall(r"https?://[^\s\"'<>]+\.apk\b", html, re.IGNORECASE)))

    keywords_found = sorted({
        kw for kw in (
            "slot", "gacor", "maxwin", "rtp", "togel", "deposit", "withdraw", "wd",
            "pragmatic", "pg soft", "habanero", "bonus new member", "link alternatif",
            "qris", "dana", "ovo", "gopay", "bca", "bri", "mandiri", "bni",
        )
        if re.search(rf"\b{re.escape(kw)}\b", text, re.IGNORECASE)
    })

    mirror_links: list[str] = []
    favicon_url: str | None = None
    for tag in soup.find_all("link"):
        rel = [r.lower() for r in (tag.get("rel") or [])]
        if any("icon" in r for r in rel) and tag.get("href"):
            favicon_url = urljoin(base_url, tag["href"])
            break
    if not favicon_url:
        favicon_url = urljoin(base_url, "/favicon.ico")

    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        label = a.get_text(" ", strip=True).lower()
        if any(tok in label or tok in href.lower() for tok in ("alternatif", "mirror", "login", "daftar", "rtp")):
            full = urljoin(base_url, href)
            if full.startswith("http"):
                mirror_links.append(full)

    return {
        "title": soup.title.get_text(strip=True) if soup.title else "",
        "text_length": len(text),
        "text_excerpt": text[:15000],
        "trackers": {
            "google_analytics": ga_ids,
            "google_tag_manager": gtm_ids,
            "google_adsense": adsense_ids,
            "meta_pixel": meta_pixels,
        },
        "nmid_candidates": nmid_ids,
        "apk_urls": apk_urls,
        "keywords_found": keywords_found,
        "favicon_url": favicon_url,
        "candidate_links": sorted(set(mirror_links))[:25],
    }


def fetch_page(url: str) -> dict[str, Any]:
    """Read-only HTTP GET capturing headers, redirect hops, body hash, and extracted signals."""
    try:
        r = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": USER_AGENT},
            allow_redirects=True,
        )
        hops = [{"url": h.url, "status": h.status_code} for h in r.history] + [
            {"url": r.url, "status": r.status_code}
        ]
        html = r.text
        sha256 = hashlib.sha256(r.content).hexdigest()
        signals = extract_signals_from_html(r.url, html)
        favicon_hash = None
        if signals.get("favicon_url"):
            try:
                fav = requests.get(signals["favicon_url"], timeout=8, headers={"User-Agent": USER_AGENT})
                if fav.status_code == 200 and fav.content:
                    favicon_hash = shodan_favicon_hash(fav.content)
            except Exception:
                pass
        return {
            "requested_url": url,
            "final_url": r.url,
            "status_code": r.status_code,
            "headers": dict(r.headers),
            "redirect_hops": hops,
            "content_sha256": sha256,
            "favicon_mmh3": favicon_hash,
            "signals": signals,
            "raw_html": html,
        }
    except Exception as exc:
        return {"requested_url": url, "error": str(exc)}


def find_browser_executable() -> str | None:
    """Locate Edge or Chrome binary on Windows for headless screenshot capture."""
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ]
    for c in candidates:
        if Path(c).exists():
            return c
    return shutil.which("msedge") or shutil.which("chrome")


def capture_screenshot(url: str, out_raw_png: Path, out_framed_png: Path, captured_at_wib: str) -> bool:
    """Capture unmodified page screenshot via headless Edge/Chrome and frame it with URL + timestamp bar."""
    browser = find_browser_executable()
    if not browser:
        return False
    out_raw_png.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        browser,
        "--headless",
        "--disable-gpu",
        "--hide-scrollbars",
        "--virtual-time-budget=9000",
        "--window-size=1440,900",
        f"--screenshot={out_raw_png}",
        url,
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if proc.returncode != 0 or not out_raw_png.exists():
            return False
        img = Image.open(out_raw_png).convert("RGB")
        bar_h = 44
        framed = Image.new("RGB", (img.width, img.height + bar_h), (242, 244, 248))
        framed.paste(img, (0, bar_h))
        draw = ImageDraw.Draw(framed)
        draw.rectangle([(0, 0), (img.width, bar_h - 1)], fill=(25, 32, 44))
        label = f"URL: {url}   |   Captured: {captured_at_wib}   |   Raw DOM unmodified"
        draw.text((16, 14), label[:160], fill=(240, 244, 250), font=ImageFont.load_default())
        framed.save(out_framed_png, optimize=True)
        return True
    except Exception:
        return False


BLOCKPAGE_MARKERS = (
    "akses website diblokir",
    "internet positif",
    "internet sehat",
    "trustpositif",
    "situs ini diblokir",
    "website diblokir",
    "diskominfo",
    "mercusuar.uzone",
    "lamanlabuh",
    "konten negatif",
)

PARKED_MARKERS = (
    "domain is for sale",
    "buy this domain",
    "this domain is parked",
    "sedoparking",
    "hugedomains",
    "dan.com/buy-domain",
)


def classify_site_status(home: dict[str, Any]) -> dict[str, str]:
    """Detect whether fetched homepage is live target vs ISP blockpage, parked, or dead (Rule 9.1 #6)."""
    if "error" in home or not home.get("status_code"):
        return {"status": "MATI_ERROR", "reason": str(home.get("error", "Tidak ada respons HTTP"))}
    code = int(home["status_code"])
    sig = home.get("signals") or {}
    haystack = " ".join([
        str(home.get("final_url", "")),
        str(sig.get("title", "")),
        str(sig.get("text_excerpt", "")[:2000]),
    ]).lower()
    for m in BLOCKPAGE_MARKERS:
        if m in haystack:
            return {"status": "DIBLOKIR", "reason": f"Terdeteksi halaman blokir ({m})"}
    for m in PARKED_MARKERS:
        if m in haystack:
            return {"status": "PARKIR", "reason": f"Terdeteksi domain parkir ({m})"}
    if code >= 400:
        return {"status": "MATI_ERROR", "reason": f"HTTP {code}"}
    return {"status": "AKTIF_LAYAK", "reason": f"HTTP {code} aktif"}


def resolve_group_slug(domain: str, explicit_group: str | None = None) -> str:
    """Group runs by brand/keyword folder under cases/ so related domains stay organized."""
    if explicit_group and explicit_group.strip():
        return re.sub(r"[^a-zA-Z0-9_-]", "_", explicit_group.strip().lower())
    reg = etld_plus_one(domain)
    if CASES_DIR.exists():
        existing = sorted(
            (d.name for d in CASES_DIR.iterdir() if d.is_dir() and not d.name.startswith("_")),
            key=len,
            reverse=True,
        )
        for name in existing:
            if len(name) >= 4 and name.lower() in reg.lower():
                return name
    stem = reg.split(".")[0]
    return re.sub(r"[^a-z0-9_-]", "_", stem.lower()) or "other"


def run_recon(
    raw_domain: str,
    extra_paths: list[str],
    with_ai: bool = False,
    capture_shot: bool = True,
    case_name: str | None = None,
    group_name: str | None = None,
) -> Path:
    """Run full passive OSINT pipeline for a single seed domain and persist artifacts."""
    domain = normalize_domain(raw_domain)
    if is_forbidden_gov_domain(domain):
        raise ValueError(f"DILARANG menyentuh/memindai domain pemerintah (.go.id / .mil.id): {domain}")
    reg_domain = etld_plus_one(domain)
    now_dt = datetime.now(WIB)
    now_wib = now_dt.isoformat(timespec="seconds")
    group_slug = resolve_group_slug(domain, group_name)
    folder_name = case_name.strip() if case_name else f"{domain}_{now_dt.strftime('%Y%m%d_%H%M%S')}"
    case_dir = CASES_DIR / group_slug / folder_name
    raw_dir = case_dir / "raw"
    shots_dir = case_dir / "screenshots"
    raw_dir.mkdir(parents=True, exist_ok=True)
    shots_dir.mkdir(parents=True, exist_ok=True)

    print(f"[1/5] Querying DNS, RDAP, TLS SAN, crt.sh for {domain} (eTLD+1: {reg_domain}) ...")
    dns_info = query_dns(domain)
    rdap_info = query_rdap(reg_domain)
    tls_sans = query_tls_san(domain)
    crtsh_domains = sorted(set(query_crtsh(domain) + (query_crtsh(reg_domain) if reg_domain != domain else [])))

    print(f"[2/5] Fetching homepage (read-only GET) https://{domain}/ ...")
    home = fetch_page(f"https://{domain}/")
    if "error" in home:
        home = fetch_page(f"http://{domain}/")

    site_status = classify_site_status(home)
    if site_status["status"] != "AKTIF_LAYAK":
        print(f"[BAHAYA DQ] Status domain {domain}: {site_status['status']} ({site_status['reason']}) — JANGAN disubmit!")

    if home.get("raw_html") and site_status["status"] == "AKTIF_LAYAK":
        (raw_dir / "home.html").write_text(home["raw_html"], encoding="utf-8", errors="replace")
    home.pop("raw_html", None)

    extra_pages: dict[str, Any] = {}
    screenshots: dict[str, str] = {}
    if site_status["status"] == "AKTIF_LAYAK":
        for p in extra_paths:
            path = p if p.startswith("/") else f"/{p}"
            target_url = f"https://{domain}{path}"
            print(f"[3/5] Fetching public path {target_url} ...")
            res = fetch_page(target_url)
            if res.get("raw_html") and classify_site_status(res)["status"] == "AKTIF_LAYAK":
                safe_name = re.sub(r"[^a-zA-Z0-9_-]", "_", path.strip("/")) or "page"
                (raw_dir / f"{safe_name}.html").write_text(res["raw_html"], encoding="utf-8", errors="replace")
            res.pop("raw_html", None)
            extra_pages[path] = res

        if capture_shot:
            print("[4/5] Capturing timestamped browser screenshot ...")
            target_shot_url = home.get("final_url") or f"https://{domain}/"
            raw_png = raw_dir / "home_raw.png"
            framed_png = shots_dir / "home_framed.png"
            if capture_screenshot(target_shot_url, raw_png, framed_png, now_wib):
                screenshots["home"] = str(framed_png)
            for path, pdata in extra_pages.items():
                if pdata.get("status_code") == 200:
                    safe_name = re.sub(r"[^a-zA-Z0-9_-]", "_", path.strip("/")) or "page"
                    r_png = raw_dir / f"{safe_name}_raw.png"
                    f_png = shots_dir / f"{safe_name}_framed.png"
                    if capture_screenshot(pdata.get("final_url", f"https://{domain}{path}"), r_png, f_png, now_wib):
                        screenshots[path] = str(f_png)

    ai_analysis: dict[str, Any] | None = None
    if with_ai and site_status["status"] == "AKTIF_LAYAK":
        print("[5/5] Sending extracted public text to DeepSeek Uncensored via Netra ...")
        client = NetraClient()
        combined_text = home.get("signals", {}).get("text_excerpt", "")
        for path, pdata in extra_pages.items():
            if pdata.get("status_code") == 200:
                combined_text += f"\n\n--- PATH {path} ---\n" + pdata.get("signals", {}).get("text_excerpt", "")
        hints = {
            "keywords_found": home.get("signals", {}).get("keywords_found", []),
            "trackers": home.get("signals", {}).get("trackers", {}),
            "nmid_candidates": home.get("signals", {}).get("nmid_candidates", []),
        }
        ai_analysis = client.analyze_evidence_text(domain, combined_text, hints)
    else:
        print("[5/5] Skipping Netra AI call (--with-ai tidak diaktifkan; aktifkan saat hari-H dengan NETRA_API_KEY).")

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
        "tools_used": [
            "python-requests",
            "dnspython",
            "rdap.org",
            "crt.sh",
            "headless-chromium" if screenshots else "none",
        ],
    }

    out_json = case_dir / "case_data.json"
    out_json.write_text(json.dumps(case_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Selesai! Case tersimpan di: {out_json}")
    return out_json


def main() -> None:
    parser = argparse.ArgumentParser(description="Hackathon 303 Passive OSINT Collector")
    parser.add_argument("domain", help="Seed domain atau URL target")
    parser.add_argument("--paths", nargs="*", default=["/link-alternatif", "/rtp", "/deposit"], help="Path publik tambahan")
    parser.add_argument("--with-ai", action="store_true", help="Kirim teks bukti ke DeepSeek Uncensored via Netra")
    parser.add_argument("--no-screenshot", action="store_true", help="Lewati pengambilan screenshot browser")
    parser.add_argument("--case-name", help="Nama folder output khusus di dalam cases/<grup>/ (default: <domain>_<timestamp>)")
    parser.add_argument("--group", help="Nama folder grup merek/klaster di dalam cases/ (default: deteksi otomatis dari domain)")
    args = parser.parse_args()
    run_recon(
        args.domain,
        args.paths,
        with_ai=args.with_ai,
        capture_shot=not args.no_screenshot,
        case_name=args.case_name,
        group_name=args.group,
    )


if __name__ == "__main__":
    main()
