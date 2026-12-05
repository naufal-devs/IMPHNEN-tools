# IMPHNEN-tools — Hackathon 303 Passive OSINT & Dossier Toolkit

> **Context for AI Assistants & Teammates Pulling This Repo:**
> This toolkit is built specifically for **Hackathon 303: Berantas Web Ilegal di Indo** (organized by IMPHNEN, supported by AMD & Netra Runtime).
> Its job is to automate **100% passive, read-only OSINT evidence collection**, route required AI analysis through **DeepSeek Uncensored via Netra Runtime**, build **synchronized `dossier.pdf` (with selectable text layer) + `claims.json`**, and enforce **deterministic pre-submission compliance checks** so the team avoids disqualification (`[DQ]`) or score penalties (`[KOREKSI]`).

---

## 1. Critical Competition Rules (Read Before Running Anything!)

If you are an AI assistant operating on another machine, **strictly follow these rules**:

1. **Passive OSINT Only — Never Touch or Modify Target Systems:**
   - Only use read-only `GET`/`HEAD`, public DNS/DoH, public RDAP/WHOIS, TLS handshake SANs, `crt.sh`, `urlscan.io`, and unmodified headless browser screenshots.
   - Do **not** run vulnerability scanners, brute-forcers, exploit payloads, or DOM edits.
2. **Mandatory Netra AI Usage (Disqualification if Missing):**
   - Required endpoint: `https://api.netraruntime.com/v1` (OpenAI-compatible; overrides via `NETRA_BASE_URL` in `.env`)
   - Required model: `deepseek/deepseek-v4.1-flash:uncensored`
   - Rate limit: **30 RPM** per team key (toolkit enforces 25 RPM + retry on HTTP `429`).
   - **NEVER commit `.env` or share `NETRA_API_KEY` outside the team (`[DQ]`).**
   - AI is an assistant for extraction, classification, summarization, and pre-audit review — **final verification against raw HTTP responses must be done by the human team**.
3. **Never Touch Government Domains (`.go.id` / `.mil.id`):**
   - Strictly stay within legal & ethical bounds — focus only on illegal/gambling websites. `osint_recon.py` and `validate_submission.py` block `.go.id` / `.mil.id` domains automatically.
4. **Never Submit Dead, Blocked, or Parked Domains (`[DQ]` Trap):**
   - Submitting blocked/dead/parked domains triggers `-2` points per finding and **3x = `[DQ]`**.
   - `osint_recon.py` and `validate_submission.py` automatically detect Indonesian ISP/Diskominfo/TrustPositif blockpages and parked domains and mark them `DIBLOKIR` / `PARKIR` (`DILEWATI_BAHAYA_DQ`).
5. **Scoring Math & Anti-Farming Rules:**
   - **Cap = 20 points per cluster.** Maximum **4 clusters** count at full value (cluster 5+ = `0.5x`).
   - **Cluster attribution:** `KLASTER_*` points go to the **first reporter** of that cluster; `KLASTER_DOSSIER`, `KLASTER_10`, `PAY_*`, and `ACT_*` go to the **best evidence package**.
   - Clusters require **`>= 2` signals from `>= 2` independent signal classes** (weak signals like shared CDN IP, NS pair, or ASN alone are rejected).
   - **Subdomain anti-farming:** Subdomains sharing the same registered domain (`eTLD+1`) count as **1 domain**, not multiple cluster members or separate submissions.
   - `ACT_*` milestones are **not summed** (only the highest `ACT_*` counts, max 5 pts), and point-5 items require >=1 valid item of points 1–4; `JURI` items require >=1 valid `AUTO` item.
   - `dossier.pdf` must be `<= 25 MB` and **must contain a text layer**. `found_at` must be ISO 8601 with timezone and `<= 24 hours` before submission.

---

## 2. Repository Structure & Module Roles

| File | Purpose |
| :--- | :--- |
| `constants.py` | Official Hackathon 303 `ITEM_CATALOG` (`item_code`, points, `AUTO`/`SEMI`/`JURI` class), Netra model/endpoint constants, and scoring caps. |
| `netra_client.py` | OpenAI-compatible client for `https://api.netra.sh/v1` (`deepseek/deepseek-v4.1-flash:uncensored`) with 25 RPM sliding-window limiter, HTTP 429 retry, JSONL audit logging (`logs/netra_usage.jsonl`), evidence extraction, keyword generation, and pre-audit review. |
| `osint_recon.py` | Passive OSINT collector per `seed_domain`. Saves each run into a distinct folder under `cases/<domain>_<timestamp>/` (or `--case-name`), collects DNS, RDAP (with IANA TLD bootstrap fallback for `.live`/etc.), TLS SAN, `crt.sh`, HTTP headers, redirect hops, Shodan-compatible favicon `mmh3` hash, GA/GTM/AdSense/Meta Pixel/APK URLs, blockpage/parked status check, and timestamped URL-framed screenshots via headless Edge/Chrome. |
| `dossier_builder.py` | Builds `dossier.pdf` (via headless Edge/Chrome `--print-to-pdf` with selectable text layer) and `claims.json` using **2-pass rendering** so every `evidence_page` matches the exact physical PDF page number. Supports `override.json` for manual cluster/payment/abuse ticket additions. |
| `validate_submission.py` | Deterministic validator checking Lampiran C, Section 5/6/9, and physical PDF page checks (`EVID_BASIC` screenshot presence, `ADS_REDIRECT` hop chains, `ADS_STORE` links, `KLASTER_*` concrete evidence column, zero empty pages), plus `--ask-ai` Netra pre-audit review. |
| `batch_runner.py` | Reads `targets.csv` (Excel-compatible UTF-8-SIG), runs `osint_recon.py` per target, skips blocked/dead/parked targets, optionally builds & validates PDFs (`--build`), and writes `hasil_cek_targets.csv`. |
| `screen_links.py` | Low-CPU, zero-browser sequential screener for large JSON link lists (`links.json`), detecting `AKTIF_LAYAK` vs `DIBLOKIR`/`MATI_ERROR`, checking `/deposit` hints, and mapping shared tracker/favicon clusters (`cluster_map.json`). |
| `build_submissions.py` | Sequential 1-by-1 dossier builder that picks 1 representative per unique cluster from `cluster_map.json`, avoids parallel laptop lag, builds `dossier.pdf` + `claims.json`, and validates each package. |
| `batch_build_organized.py` | Organized sequential builder separating validated `dossier.pdf` + `claims.json` packages into `01_ada_klaster/` (multi-domain clusters) and `02_independen/` (single standalone targets) with automatic tracker-collision guard and `INDEX_SUBMISSIONS.csv`. |
| `QA_RULES.md` | Zero-tolerance QA guardrails and anti-regression checklist enforced before any submission. |
| `.env.example` | Template for `NETRA_API_KEY`. Copy to `.env` locally (never commit `.env`). |
| `targets.example.csv` | Template for `targets.csv` (`url,kategori,catatan_tim`). |
| `override.example.json` | Template for manual enrichment (`cluster_domains`, `payments`, `actions`, `apk_urls`, `mirror_domains`, `legal_claims`). |

---

## 3. Setup on a New Device

### Prerequisites
- Python **3.10+** (tested on Python 3.14 Windows)
- **Microsoft Edge** or **Google Chrome** installed locally (used in `--headless` mode for browser screenshots and HTML-to-PDF rendering with text layers).

### Installation
```powershell
git clone https://github.com/naufal-devs/IMPHNEN-tools.git
cd IMPHNEN-tools
python -m pip install -r requirements.txt
Copy-Item .env.example .env
Copy-Item targets.example.csv targets.csv
```
Edit `.env` and set your team's `NETRA_API_KEY` from the `imphnen` dashboard.

---

## 4. Usage Workflows

### A. Single Domain Workflow (Full Evidence + AI + Dossier + Validation)
```powershell
# 1. Passive recon + Netra DeepSeek extraction (creates unique folder under cases/)
python osint_recon.py https://target-domain.xyz --with-ai --case-name target_01

# 2. (Optional) Copy override.example.json to cases/target_01/override.json and add
#    verified cluster domains, /deposit payment instruments, or real abuse ticket IDs.

# 3. Build synchronized dossier.pdf & claims.json
python dossier_builder.py cases/target_01/case_data.json `
  --team "Nama Tim" `
  --contact "ketua@email.com" `
  --submission-id "SUB-001" `
  --override cases/target_01/override.json

# 4. Run deterministic Lampiran C checks + DeepSeek Netra pre-audit review
python validate_submission.py cases/target_01/claims.json cases/target_01/dossier.pdf --ask-ai
```

> **Tip for cloaked landing pages:** If the homepage hides gambling keywords behind SEO copy while `/account/login/` or `/game/` holds the actual content, pass `--paths /account/login/ /link-alternatif /rtp /deposit` to `osint_recon.py`.

### B. Batch Screening Workflow from Excel/CSV (`targets.csv`)
Put all candidate URLs into `targets.csv`, then run:
```powershell
# Fast screening + auto-build dossiers for AKTIF_LAYAK targets (with Netra AI)
python batch_runner.py --with-ai --build --ask-ai --team "Nama Tim" --contact "ketua@email.com"
```
Open `hasil_cek_targets.csv` in Excel to see which domains are `AKTIF_LAYAK` vs `DIBLOKIR`/`MATI_ERROR`, estimated `AUTO` points, discovered trackers/APKs, registrar abuse emails, and exact output folder paths.

### C. Large Link List (`links.json`) Sequential Screening & Cluster Build
```powershell
# 1. Fast lag-free sequential triage (no browser spawned)
python -u screen_links.py --input path/to/links.json --output hasil_links_triage.csv --clusters cluster_map.json

# 2. Build 1 dossier per unique cluster sequentially (zero parallel lag; use --limit 0 for all)
python -u build_submissions.py --limit 6 --with-ai --ask-ai --team "Nama Tim" --contact "ketua@email.com"

# 3. Build & organize into 01_ada_klaster/ vs 02_independen/ (with anti-tracker-collision guard)
python -u batch_build_organized.py --team "Nama Tim" --contact "ketua@email.com" --limit 60 --with-ai --ask-ai
```

See `QA_RULES.md` for mandatory zero-regression quality gates before uploading any dossier.

---

## 5. What Gets Uploaded to the Committee Portal?
For each passing cluster folder in `cases/<folder>/`, upload only:
1. `seed_domain` (lowercase, no `www`, no path/port)
2. `claims.json`
3. `dossier.pdf` (<= 25 MB, with text layer)

Keep `raw/`, `screenshots/`, `logs/netra_usage.jsonl`, and abuse ticket confirmations locally for the 6–14 Dec audit phase.
