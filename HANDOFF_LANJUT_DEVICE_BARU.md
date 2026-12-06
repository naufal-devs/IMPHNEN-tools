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

## 3. Status Terakhir (2026-12-06 12:04 WIB) — Total 102 Entri

- **Sudah diupload (`build/submissions_ready/03_sudah_diupload/`):** **21** submission (`REVISI_OK_SUDAH_UPLOAD`, termasuk `SUB-000041` `rr78933.com` → Portal `CL-00664`).
- **Siap upload (`build/submissions_ready/01_ada_klaster/` & `02_independen/`):** **34** folder berakhiran `__REVISI_OK` (sudah dipisah bersih dari yang belum revisi).
- **Belum berstatus `REVISI_OK` (`build/submissions_ready/04_belum_revisi/`):** **47** folder (**39** kandidat aktif + **8** `SKIP` bentrok/non-judol).

| ID | Seed Domain | Klaster | Skor | Status |
|---|---|---:|---:|---|
| `SUB-000009` | `gading389.space` | 1 | 11 -> 11/20 | `REVISI_OK` |
| `SUB-000010` | `t6g7.rosereports.com` | 11 | 22 -> 20/20 | `REVISI_OK` |
| `SUB-000019` | `jnetoto.uk` | 5 | 22 -> 20/20 | `REVISI_OK` |
| `SUB-000021` | `lymediseasesupportnetwork.org` | 9 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000022` | `mobile.loginbolasenja.info` | 3 | 19 -> 19/20 | `REVISI_OK` |
| `SUB-000027` | `wow99.quest` | 4 | 22 -> 20/20 | `REVISI_OK` |
| `SUB-000028` | `71h12.com` | 14 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000029` | `77amanbola.xyz` | 9 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000031` | `arenadebatalla.com` | 13 | 20 -> 20/20 | `REVISI_OK` |
| `SUB-000032` | `d390vi4yt5.com` | 14 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000035` | `g0hiqlt.com` | 15 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000036` | `iamhumanfilm.com` | 3 | 22 -> 20/20 | `REVISI_OK` |
| `SUB-000037` | `jonathanscottlavine.com` | 4 | 14 -> 14/20 | `REVISI_OK` |
| `SUB-000038` | `login-sbobet.universalstreetgames.com` | 5 | 22 -> 20/20 | `REVISI_OK` |
| `SUB-000042` | `togel.tamanbidadari.site` | 2 | 7 -> 7/20 | `REVISI_OK` |
| `SUB-000043` | `uhecc08n9.com` | 9 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000044` | `wallet77.net` | 3 | 19 -> 19/20 | `REVISI_OK` |
| `SUB-000049` | `menujusukses.vip` | 7 | 22 -> 20/20 | `REVISI_OK` |
| `SUB-000051` | `stasiunplay.live` | 8 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000052` | `chabadofbacalar.com` | 8 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000054` | `link6.senyumtoto-vip.com` | 10 | 28 -> 20/20 | `REVISI_OK` |
| `SUB-000056` | `login.aauw-il.org` | 6 | 22 -> 20/20 | `REVISI_OK` |
| `SUB-000058` | `radio-taxi.es` | 5 | 21 -> 20/20 | `REVISI_OK` |
| `SUB-000151` | `atlaswineandliquors.com` | 5 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000153` | `baru.titisupport.com` | 5 | 16 -> 16/20 | `REVISI_OK` |
| `SUB-000156` | `bola.bbm88a.makeup` | 10 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000164` | `halterofiliamadrid.com` | 0 | 19 -> 19/20 | `REVISI_OK` |
| `SUB-000166` | `jamtrik.com` | 5 | 16 -> 16/20 | `REVISI_OK` |
| `SUB-000170` | `login8.gacoan88jp.com` | 5 | 19 -> 19/20 | `REVISI_OK` |
| `SUB-000173` | `paris123sukses.xyz` | 5 | 19 -> 19/20 | `REVISI_OK` |
| `SUB-000177` | `slot88kecil.com` | 2 | 22 -> 20/20 | `REVISI_OK` |
| `SUB-000178` | `topbola16.site` | 4 | 19 -> 19/20 | `REVISI_OK` |
| `SUB-000180` | `wisslot.com` | 8 | 25 -> 20/20 | `REVISI_OK` |
| `SUB-000181` | `woles4dup.com` | 5 | 19 -> 19/20 | `REVISI_OK` |

---

## 4. Daftar `SKIP` Permanen (8 Entri — Jangan Disubmit / Direvisi)

- **`SUB-000005` (`airbet88pastijackpot11.xyz`)** — SKIP: memakai airbet88 / GA yg sama dg SUB-000013 (sudah upload)
- **`SUB-000008` (`salsa18nice.com`)** — SKIP: memakai GA G-4J67Q8JM32 & GTM-N887RCZ3 yg sama dg SUB-000004 (sudah upload)
- **`SUB-000017` (`bookinghorse.com`)** — SKIP: memakai meubelkayumurah.pics & NS donna/pablo Dynadot (bewokwinnodexblue.com) yg sama dg SUB-000151
- **`SUB-000024` (`shop.robo-kala.com`)** — SKIP: memakai UA-39467830-1 & GTM-KL7BC3L yg sama dg SUB-000020 (sudah upload)
- **`SUB-000059` (`vaai.la`)** — SKIP: vaai.la adalah URL shortener umum non-judol (Portugis)
- **`SUB-000152` (`b.quarkdaa.com`)** — SKIP: Quark Play (apk kasual/domino dl.quarkdominos.com, tanpa bukti judol eksplisit)
- **`SUB-000157` (`budaya4dtogel1.com`)** — SKIP: www.budaya4d.com memakai GA G-X26HYP4083 & Pixel 165971065669324 yg sama dg SUB-000026
- **`SUB-000171` (`nonnamariaspizzeriamenu.com`)** — SKIP: AMP linkshortener-ai88.com -> airbet88pastijackpot13.xyz (GA G-T9MGEMJYS7 sama dg SUB-000013)

---

## 5. Sisa Antrean Aktif Belum `REVISI_OK` (39 Domain di `04_belum_revisi/`)

Detail lengkap selalu cek `build/submissions_ready/INDEX_SUBMISSIONS.csv` (`status_revisi == ""` & tidak diawali `SKIP:`). Daftar sisa aktif saat handoff:

`SUB-000011` (eraplay88gg.com), `SUB-000030` (8812aosql.com), `SUB-000034` (fku478u4r.com), `SUB-000039` (q9o5.v0n2f4b.com), `SUB-000040` (rejekislots7.com), `SUB-000045` (z399vv3g.com), `SUB-000053` (eji650ul3q.big198.com), `SUB-000055` (ln.run), `SUB-000057` (magicly.bio), `SUB-000150` (4c8sy6.com), `SUB-000154` (bersama365online.com), `SUB-000155` (bigdrimliga.xyz), `SUB-000158` (cv7771.com), `SUB-000159` (f3231.com), `SUB-000160` (fb333.win), `SUB-000161` (gateway.macau303.city), `SUB-000162` (go2idr.com), `SUB-000163` (greatfalls-sc.org), `SUB-000165` (hot128.vip), `SUB-000167` (jodohtotogas12117.pro), `SUB-000168` (kraken128.co), `SUB-000169` (l7774.com), `SUB-000172` (pandoratt.com), `SUB-000174` (rajatechgroup.com), `SUB-000175` (rp4hub.com), `SUB-000176` (sdmuh1waru.com), `SUB-000179` (webyourcompany.com), `SUB-000182` (08anueodn5jf.com), `SUB-000183` (2.hongkongtoto.art), `SUB-000184` (222ik.lat), `SUB-000185` (3rkkk.com), `SUB-000186` (663id.com), `SUB-000187` (666ff22.com), `SUB-000188` (666i2k.com), `SUB-000189` (6rtwd.com), `SUB-000190` (777yk3kg.com), `SUB-000191` (99rk123abc.com), `SUB-000192` (9n9n7f.com), `SUB-000193` (about.physiotherapie-thieme-heiligenstadt.de)

---

## 6. Instruksi Cara Kerja Lanjutan

1. **Kerjakan satu per satu (strict 1-by-1, jangan ditumpuk):** Sebelum membangun, cek silang bentrok `trackers` / `cluster_claim` / `crtsh_domains` terhadap seluruh entri `REVISI_OK` + `REVISI_OK_SUDAH_UPLOAD`.
2. **Validasi wajib:** Jalankan `dossier_builder.py`, lalu `validate_submission.py --ask-ai` (catatan: `netra_client.py` sudah mendukung fallback `api.netraruntime.com` <-> `api.netra.sh` dengan 8x retry), cek `pypdf` agar tiap `evidence_page` punya `images_on_page >= 1` dan 0 nomor HP mentah.
3. **Ekspor & Rapikan:** Pindahkan hasil ke `01_ada_klaster/` atau `02_independen/` dengan akhiran `__REVISI_OK`, hapus draft lama dari `04_belum_revisi/`, dan sinkronkan `INDEX_SUBMISSIONS.csv` + `REKAP_REVISI.md` (jangan membuat folder pemetaan klaster lagi; cukup pemisahan `01_ada_klaster`, `02_independen`, `03_sudah_diupload`, `04_belum_revisi`).
4. **Perhatikan usia `found_at` (<= 24 jam):** Jika kasus lama dari `2026-12-05` sudah mendekati/melewati 24 jam saat divalidasi ulang, segarkan `found_at` bersama hasil probe HTTP & screenshot terbaru.
