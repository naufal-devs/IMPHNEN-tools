# HANDOFF AI — HACKATHON 303 (TIM MEKARA) UNTUK DEVICE BARU

> **Catatan untuk AI di device baru:** Bacalah file ini **seluruhnya terlebih dahulu** sebelum menjalankan perintah apa pun. File ini merangkum status terbaru lomba, seluruh submission yang sudah selesai direvisi (`__REVISI_OK`), daftar bentrok klaster/tracker yang wajib dihindari, perbaikan toolkit, serta antrean kerja selanjutnya agar kamu bisa langsung melanjutkan persis dari titik terakhir tanpa mengulang pekerjaan.

---

## 1. Identitas Lomba, Tim & Aturan Kritis Portal Panitia

- **Event:** Hackathon 303: Berantas Web Ilegal di Indo
- **Tim:** `MEKARA` | **Kontak resmi:** `eralsadewa85@gmail.com`
- **Jendela Submit Live Portal:** Minggu, **6 Desember 2026 (`00.01–23.59 WIB`)**
- **Aturan Scoring & Cooldown Portal (Wajib Diperhatikan):**
  - Baik **Submit Baru** maupun **Update** mengunci form selama **5 menit (cooldown)**.
  - Maksimal **5x Update** per `seed_domain`.
  - **Cap 20 poin** per klaster/submission.
  - **4 operator terbaik** dihitung `1.0x` (operator ke-5+ `0.5x`); **submission #1–#60** dihitung `1.0x` (#61+ `0.5x`).
  - Anti-farming `eTLD+1`: beberapa subdomain dari `eTLD+1` sama hanya dihitung 1 anggota.
  - Dilarang keras menyertakan **NIK / nomor HP korban mentah** atau menyubmit domain yang diblokir (TrustPositif/Internet Positif) / parked / mati (`MATI_ERROR`).
  - **Dilarang probing domain `.go.id` / `.mil.id`** secara langsung (contoh: klaster `dukcapilagam.org` memakai domain `.org` palsu, bukan `.go.id`).
- **Temuan Penting dari Pengujian Live Portal Panitia (Submission #1 & #2):**
  - AI grader panitia memeriksa `evidence_page` (±1 halaman) pada `dossier.pdf`.
  - **Setiap `item_code` yang diklaim WAJIB memiliki minimal 1 screenshot/gambar** pada halaman buktinya (`images_on_page >= 1`). Jika halaman PDF tersebut tidak memuat gambar, panitia langsung menilai **`0 Tidak valid`** (*"Tidak dapat poin: halaman bukti tidak memuat screenshot atau gambar. Bukti wajib bergambar."*).
  - Item `DEEP_*` ditolak portal — jangan dipakai.
  - `claims.json` maksimal `64 KB` dan maksimal `40` item.
  - Endpoint AI Netra yang benar adalah `https://api.netraruntime.com/v1` dengan model `deepseek/deepseek-v4.1-flash:uncensored` (nilai `ai_used` harus menyebut `deepseek`).

---

## 2. Cara Setup Cepat di Device Baru

> **Keamanan:** File `.env` yang berisi API key DeepSeek/Netra **TIDAK pernah di-push** ke GitHub.

1. Pastikan sudah terpasang: `python` (3.11+), `git`, serta **Microsoft Edge** atau **Google Chrome** (dipakai untuk headless screenshot & render PDF).
2. Install dependensi Python:
   ```powershell
   pip install -r requirements.txt
   ```
3. Buat file `.env` dari `.env.example` lalu isi API key Netra Anda secara manual (jangan pernah commit `.env`):
   ```env
   NETRA_API_KEY=<ISI_API_KEY_NETRA_ANDA>
   NETRA_BASE_URL=https://api.netraruntime.com/v1
   ```
4. Verifikasi struktur folder hasil clone repo `opung-tools`:
   - Root repo berisi skrip toolkit (`dossier_builder.py`, `osint_recon.py`, `validate_submission.py`, `netra_client.py`, `screen_links.py`, `batch_build_organized.py`, `build_submissions.py`, dll.).
   - `cases/` berisi seluruh folder riset kasus (`case_data.json`, `override.json`, `screenshots/`, `dossier.pdf`, `claims.json`, `ai_validation_report.md`).
   - `build/submissions_ready/` berisi folder siap upload ke portal panitia (`01_ada_klaster/` dan `02_independen/`), `INDEX_SUBMISSIONS.csv`, dan `REKAP_REVISI.md`.
   - `docs_dan_panduan/` berisi panduan lengkap & folder `Panitia/`.
5. **Perbaikan Toolkit yang Sudah Diterapkan (jangan di-revert):**
   - `netra_client.py`: menggunakan `https://api.netraruntime.com/v1` + retry backoff 5xx.
   - `validate_submission.py`: memvalidasi batas ukuran `claims.json <= 64 KB`, jumlah item `<= 40`, keberadaan minimal 1 gambar di setiap halaman `evidence_page` yang diklaim, keberadaan rantai redirect nyata untuk `ADS_REDIRECT`, serta tautan `.apk`/Play Store untuk `ADS_STORE`.
   - `dossier_builder.py`: menyematkan screenshot terpisah di atas masing-masing seksi `[SEC:ACTIVE]`, `[SEC:JUDOL]`, `[SEC:CLUSTER]`, `[SEC:PAY]`, `[SEC:ADS]`, serta **sudah diperbaiki** bug `--print-to-pdf` agar selalu memakai `pdf_path.resolve()` dan menghapus PDF lama sebelum render ulang (sebelumnya path relatif menyebabkan browser headless tidak menimpa PDF lama).
   - `osint_recon.py`: memakai `--virtual-time-budget=9000` saat headless screenshot.

---

## 3. Status Terakhir: 21 Submission Sudah Direvisi (`__REVISI_OK`)

Seluruh 21 folder di bawah ini **SUDAH LULUS validasi deterministik `Lampiran C`**, seluruh `evidence_page` terverifikasi memiliki **`images_on_page >= 1`**, sudah diekspor dengan akhiran **`__REVISI_OK`** dan file penanda `_SUDAH_REVISI_SIAP_KIRIM.txt` di dalam `build/submissions_ready/`:

| ID | Seed Domain | Kategori | Hal. | Klaim | Klaster | Skor (Mentah -> Cap) | Status Portal Saat Terakhir |
|---|---|---|---:|---:|---:|---|---|
| `SUB-000001` | `igamble247game.cc` | `judol` | 12 | 12 | 9 | `25 -> 20/20` | Sudah submit #1 (versi lama hanya 12 poin; **siap Update di portal** agar 5 item nol pulih!) |
| `SUB-000002` | `kofitoto88mm.site` | `judol` | 12 | 11 | 11 | `22 -> 20/20` | Sudah submit #2 (sudah dapat `20/20` di portal; Update opsional `+0` net) |
| `SUB-000003` | `kingjr99indo.online` | `judol` | 10 | 11 | 3 | `22 -> 20/20` | Siap kirim baru |
| `SUB-000004` | `lc014.terbit128.live` | `judol` | 10 | 10 | 2 | `19 -> 19/20` | Siap kirim baru *(jangan submit `SUB-000008`)* |
| `SUB-000006` | `a.acep777.com` | `judol` | 8 | 8 | 4 | `16 -> 16/20` | Siap kirim baru |
| `SUB-000007` | `nagatoto88.baby` | `judol` | 9 | 9 | 3 | `17 -> 17/20` | Siap kirim baru *(note: Netra `--ask-ai` 503 saat itu, deterministik LULUS)* |
| `SUB-000013` | `citibet88sui.site` | `judol` | 12 | 10 | 7 | `19 -> 19/20` | Siap kirim baru *(jangan submit `SUB-000005`)* |
| `SUB-000014` | `88visa.space` | `judol` | 9 | 10 | 6 | `19 -> 19/20` | Siap kirim baru |
| `SUB-000015` | `mainb88.xyz` | `judol` | 9 | 10 | 3 | `19 -> 19/20` | Siap kirim baru |
| `SUB-000016` | `huypizzaspeed.com` | `judol` | 9 | 10 | 4 | `19 -> 19/20` | Siap kirim baru |
| `SUB-000018` | `harta138alternatif.org` | `judol` | 11 | 12 | 10 | `25 -> 20/20` | Siap kirim baru |
| `SUB-000020` | `kidultotomacau.top` | `judol` | 11 | 12 | 13 | `25 -> 20/20` | Siap kirim baru *(jangan submit `SUB-000024`)* |
| `SUB-000023` | `shakespearewallawalla.org` | `judol` | 9 | 10 | 6 | `19 -> 19/20` | Siap kirim baru |
| `SUB-000025` | `summerwren.com` | `judol` | 10 | 10 | 5 | `19 -> 19/20` | Siap kirim baru |
| `SUB-000026` | `thejuicekit.com` | `judol` | 9 | 10 | 6 | `20 -> 20/20` | Siap kirim baru *(note: Netra `--ask-ai` 503 sebelumnya; deterministik LULUS setelah tambah `EVID_KEYWORD`)* |
| `SUB-000033` | `dukcapilagam.org` | `judol` | 9 | 9 | 10 | `16 -> 16/20` | Siap kirim baru |
| `SUB-000041` | `rr78933.com` | `judol` | 11 | 13 | 22 | `28 -> 20/20` | Siap kirim baru *(klaster 22 domain RR789.APP, APK + App Store iOS, Curaçao GLH)* |
| `SUB-000046` | `dadu4dtogel.com` | `judol` | 11 | 13 | 8 | `30 -> 20/20` | Siap kirim baru |
| `SUB-000047` | `ketuaslotnusantara.com` | `judol` | 12 | 11 | 14 | `23 -> 20/20` | Siap kirim baru *(di folder `02_independen/`)* |
| `SUB-000048` | `mabcafe.com` | `judol` | 11 | 11 | 7 | `22 -> 20/20` | Siap kirim baru *(di folder `02_independen/`)* |
| `SUB-000050` | `slotunited-id.xyz` | `judol` | 12 | 11 | 5 | `22 -> 20/20` | Siap kirim baru *(di folder `02_independen/`)* |

Detail lengkap daftar & skor tersedia di `build/submissions_ready/REKAP_REVISI.md` dan `build/submissions_ready/INDEX_SUBMISSIONS.csv`.

---

## 4. DAFTAR BENTROK WAJIB HINDARI (DILARANG SUBMIT / REVISI)

Jangan pernah merevisi atau menyubmit domain berikut karena berbagi ID pelacak / klaster dengan paket bernilai lebih tinggi yang sudah `__REVISI_OK`:

- **`SUB-000005` (`airbet88pastijackpot11.xyz`)** — berbagi GA `G-T9MGEMJYS7` dengan `SUB-000013` (`citibet88sui.site`, `19/20`). **SKIP.**
- **`SUB-000008` (`salsa18nice.com`)** — berbagi `G-4J67Q8JM32` / `GTM-N887RCZ3` dengan `SUB-000004` (`lc014.terbit128.live`, `19/20`). **SKIP.**
- **`SUB-000024` (`shop.robo-kala.com`)** — berbagi `UA-39467830-1` / `GTM-KL7BC3L` dengan `SUB-000020` (`kidultotomacau.top`, `20/20`). **SKIP.**

**Aturan Wajib sebelum mulai merevisi target apa pun:** Selalu cek silang semua `trackers` (GA, GTM, Meta Pixel) dan `cluster_claim` / `crtsh_domains` target baru terhadap seluruh `21` submission `__REVISI_OK` untuk memastikan `0` bentrok!

---

## 5. Antrean Target Paling Menguntungkan Berikutnya (Sudah Disaring Bebas Bentrok)

Dari hasil penyaringan terakhir (semuanya tercek `OV=[]` terhadap paket yang sudah selesai dan aktif `HTTP 200`):

1. **`SUB-000019` (`jnetoto.uk`)** — estimasi awal `11/20`, 2 domain klaster, aktif `HTTP 200` (`2.08 MB` HTML) *(prioritas berikutnya)*
2. **`SUB-000088` (`topbola16.site`)** — estimasi awal `11/20`, 2 domain klaster, aktif `HTTP 200`
3. **`SUB-000067` (`budaya4dtogel1.com`)** — estimasi awal `11/20`, 1 domain klaster, aktif `HTTP 200`
4. **`SUB-000066` (`bola.bbm88a.makeup`)** — estimasi awal `10/20`, 2 domain klaster, aktif `HTTP 200`
5. Kandidat sisa lainnya di `build/submissions_ready/INDEX_SUBMISSIONS.csv` (filter `status_revisi == ""`, urutkan `skor_cap` tertinggi, lalu probe live HTTP, redirect chain, canonical, shortlink, APK, dan domain klaster nyata sebelum membangun ulang).

*(Opsional jika target di `INDEX_SUBMISSIONS.csv` menipis: `build/hasil_filter_judol_indo.csv` berisi `924` domain judol Indo unik yang sudah dideduplikasi klaster, sementara `131` duplikat klaster diarsipkan di `build/report/duplikat_klaster_dihapus.csv`.)*

---

## 6. Instruksi Cara Kerja yang Diminta User

1. **Kerjakan satu per satu (strict 1-by-1):** Betulkan **1 submission saja**, lalu **BERHENTI** dan laporkan ke user hasil verifikasi lengkapnya (jumlah halaman, ukuran file, estimasi skor, `images_on_page >= 1` per klaim, temuan klaster/redirect/APK, catatan pra-audit AI bila dipakai, dan path berkas). Baru lanjut ke submission berikutnya setelah user membalas `lanjutkan`.
2. **Prioritaskan yang paling menguntungkan saja:** Cari potensi penuh lewat OSINT pasif HTTP/DNS/TLS/redirect/shortlink/canonical/APK/payment pada domain tersebut (seperti yang sebelumnya menaikkan target `11–14/20` menjadi `19–20/20`), tanpa mengarang atau overclaim.
3. **Verifikasi Wajib Sebelum Menandai `__REVISI_OK`:**
   - Capture screenshot segar untuk seluruh seksi yang diklaim: `home` (`[SEC:ACTIVE]`), `/rtp` (`[SEC:JUDOL]`), `/link-alternatif` (`[SEC:CLUSTER]`), `/deposit` (`[SEC:PAY]`, bila klaim `PAY_*`), dan `ads` (`[SEC:ADS]`).
   - Pastikan tidak ada nomor HP/NIK pribadi/template pihak ketiga yang bocor di `text_excerpt` atau `override.json` (redaksi jika berasal dari template cloaking).
   - Jalankan `python dossier_builder.py --team MEKARA --contact eralsadewa85@gmail.com --submission-id SUB-XXXXXX --override <case_dir>/override.json <case_dir>/case_data.json`.
   - Jalankan `python validate_submission.py <case_dir>/claims.json <case_dir>/dossier.pdf` (dan `--ask-ai` jika API key Netra aktif).
   - Verifikasi via `pypdf` bahwa **setiap `evidence_page` pada `claims.json` memiliki `images_on_page >= 1`**.
   - Salin `dossier.pdf` & `claims.json` ke folder `build/submissions_ready/.../SUB-XXXXXX_<domain>__REVISI_OK/`, tambahkan `_SUDAH_REVISI_SIAP_KIRIM.txt`, dan perbarui `build/submissions_ready/INDEX_SUBMISSIONS.csv` + `build/submissions_ready/REKAP_REVISI.md`.
