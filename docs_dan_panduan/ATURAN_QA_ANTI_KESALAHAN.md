# ATURAN WAJIB QA & GUARDRAILS — ANTI KESALAHAN BERULANG (TIM MEKARA)

Dokumen ini berisi **peraturan keras ("Zero-Tolerance QA Gate")** yang wajib dipatuhi AI dan tim pada setiap pembuatan atau pembaruan paket submission (`dossier.pdf` + `claims.json`). Seluruh aturan di bawah disusun dari temuan nyata saat persiapan pra-lomba agar kesalahan yang sama **tidak pernah terulang** saat hari-H (**6 Desember 2026, 00.01–23.59 WIB**).

---

## ATURAN 1 — Bukti Fisik di `evidence_page` Wajib Cocok 100% (Dilarang "Klaim Ada tapi Halaman Tidak Memuat Buktinya")

1. **Screenshot & `EVID_BASIC` harus di halaman yang sama:**
   * Halaman `evidence_page` milik `EVID_BASIC` **wajib** memuat gambar screenshot beranda + bar caption (`URL` & `Captured timestamp`), bukan cuma tabel/header HTTP yang membuat gambar terdorong ke halaman berikutnya.
2. **Nol halaman PDF tanpa text layer:**
   * Setiap halaman `dossier.pdf` wajib memiliki teks yang dapat dibaca/dicari (`text layer`). Jika ada `Halaman PDF tanpa text layer`, paket **DITOLAK** dan wajib dibangun ulang.
3. **`ADS_REDIRECT` wajib memuat rantai redirect nyata:**
   * Dilarang mengklaim `ADS_REDIRECT` jika halaman `[SEC:ADS]` hanya menampilkan `[{"url": "https://seed/", "status": 200}]`. Kolom `Redirect Hops` wajib menampilkan rantai hop nyata (mis. `shortlink/mirror -> 301/302 -> target`) dan diverifikasi dari respons HTTP asli.
4. **Jangan mengklaim `PAY_*` jika halaman `/deposit` butuh login:**
   * Jika `/deposit` menyembunyikan nomor/nama rekening di balik login (seperti `igamble247game.cc`), **jangan** mengklaim `PAY_BANK` / `PAY_EWALLET`.
5. **Verifikasi link APK / Play Store sebelum klaim `ADS_STORE`:**
   * Link `.apk` atau halaman Play Store yang diklaim **wajib dicek masih aktif (`HTTP 200`)**. Jika mengembalikan `404 Not Found` (seperti temuan cabang `citibet88` tadi), jangan dicantumkan maupun diklaim.

---

## ATURAN 2 — Tabel Klaster (`[SEC:CLUSTER]`) Wajib Memuat Nilai Bukti Konkret Per Domain

1. **Dilarang menulis teks kelas sinyal yang seragam di seluruh baris tanpa nilai bukti nyatanya.**
2. Setiap baris domain anggota klaster di `[SEC:CLUSTER]` **wajib** mencantumkan kolom **`Nilai Bukti Konkret`** per domain (contoh nyata: ID `GA G-...`, `GTM-...`, `Meta Pixel`, target `rel="canonical"`, kode redirect `301/302 -> ...`, tautan `.apk` identik, konfigurasi JSON publik, atau `TLS SAN`/`crt.sh`).
3. Tetap wajib memenuhi **minimal 2 kelas sinyal independen** — dilarang memakai `ns_pair`, `shared_ip`, atau `asn` sebagai bukti klaster tunggal.

---

## ATURAN 3 — Verifikasi Ketat Metadata Resmi Tim MEKARA (Anti-Placeholder & Anti-Typo)

Sebelum menganggap PDF dan `claims.json` selesai, cek karakter per karakter:
* `team` = **`"MEKARA"`** (bukan `"Tim Latihan"`)
* `contact` = **`"eralsadewa85@gmail.com"`** (perhatikan angka **`85`**, bukan `83` dan bukan `ketua@example.com`!)
* `submission_id` = ID berurut resmi (`SUB-000001`, dst.), bukan awalan `LATIHAN-`
* `found_at` = format ISO 8601 + `+07:00` pada **hari lomba 6 Desember 2026** (`<= 24 jam` sebelum submit)
* `ai_used` = `["deepseek/deepseek-v4.1-flash:uncensored via Netra (api.netraruntime.com)"]` (wajib menyebut **`deepseek`**, ukuran `claims.json` <= 64 KB, maksimal 40 item!)

---

## ATURAN 4 — Wajib Audit Isi PDF Fisik Setelah Build (Bukan Mengira-ngira)

Setiap selesai membangun atau mengedit paket submission, AI **wajib** menjalankan kedua pemeriksaan ini:
1. **Validator deterministik + AI Netra:**
   ```powershell
   python -u D:\Lomba\IMPHNEN\toolkit\validate_submission.py <path\claims.json> <path\dossier.pdf> --ask-ai
   ```
   *(Urutan argumen wajib: **`claims.json` dulu, lalu `dossier.pdf`** — jangan terbalik!)*
2. **Audit halaman per `item_code`:** Pastikan `len(empty_pages) == 0`, halaman `EVID_BASIC` benar-benar mengandung gambar (`images >= 1`), halaman `ADS_REDIRECT` benar-benar mengandung tanda `301`/`302 ->`, dan halaman `[SEC:CLUSTER]` memuat bukti konkret tiap domain.

---

## ATURAN 5 — Anti-Duplikat & Anti-Bentrok Klaster

1. **1 Klaster = 1 Folder = 1 Submission.** Jangan menyimpan dua folder aktif untuk domain/klaster yang sama di `toolkit/cases/`.
2. Sebelum memproses kandidat baru dari `build/hasil_filter_judol_indo.csv`, wajib cek silang `eTLD+1`, `trackers`, `apk_urls`, `favicon_mmh3`, dan judul terhadap seluruh klaster yang sudah ada di `cases/`, `build/links.json`, serta arsip **`build/report/duplikat_klaster_dihapus.csv`**.
3. Domain di `build/report/duplikat_klaster_dihapus.csv` **dilarang** disubmit sebagai klaster baru (hanya boleh dimanfaatkan sebagai mirror pendamping pada klaster induknya).

---

## ATURAN 6 — Disiplin Lingkungan Kerja (Windows PowerShell, CPU Laptop & Keamanan Git)

1. **Shell Windows PowerShell 5.1:** Jangan gunakan `&&` atau `||`. Gunakan `;` dan cek `$LASTEXITCODE`.
2. **Eksekusi Berurutan 1-per-1:** Pengambilan bukti + render headless Edge/Chrome harus jalan **berurutan satu per satu** (jangan paralelkan banyak browser sekaligus agar laptop tidak lag/hang).
3. **Privasi Repo & API Key:** Jangan pernah melakukan `git add -f` pada `.env`, `cases/`, `logs/`, `build/`, `*.pdf`, atau `*.png`. Pastikan `NETRA_API_KEY` hanya ada di `toolkit\.env` lokal.
4. **Larangan Mutlak `.go.id` / `.mil.id`:** Dilarang memprobe pasif, memindai, maupun melaporkan domain `.go.id` atau `.mil.id`.

---

## ATURAN 7 — Strategi Skor "Sudah 20 Poin = Stop Poles" & Jalur VIP Update Bukti

1. Jika sebuah klaster sudah mencapai **cap `20/20`** dengan item `AUTO` yang kuat, hentikan polesan tambahan pada klaster itu dan segera lanjut ke klaster unik baru berikutnya menuju kuota **60 submission penuh (`1.0x`)**.
2. **Aturan Preview & Jeda 5 Menit (Playbook 5 Des 2026):** Di halaman `/hackaton-anti-judol/submit`, selalu cek kotak **`Diabaikan`** sebelum klik Kirim. **Setiap kirim (baik submission BARU maupun UPDATE) memicu jeda terkunci 5 menit**, jadi kirim langsung paket matang berpoin tinggi (maksimal 5 update per `seed_domain`, dan setiap update wajib mengunggah ulang kedua file `claims.json` + `dossier.pdf`).
3. Pastikan sebelum jam submit pertama di hari-H, panggilan API Netra (`logs/netra_usage.jsonl` & dashboard `imphnen`) benar-benar sudah tercatat.
