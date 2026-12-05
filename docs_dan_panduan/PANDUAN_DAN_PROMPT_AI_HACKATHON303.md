# MASTER PLAYBOOK & PROMPT AI — HACKATHON 303: BERANTAS WEB ILEGAL DI INDO

Dokumen ini adalah panduan lengkap, aturan resmi, inventaris data, serta **instruksi langsung untuk AI** yang menerima file ini (bersama contoh `contoh-submission.pdf` dan `contoh-claims (1).json`) guna membantu tim **MEKARA** mengeksekusi kompetisi secara akurat, aman, dan patuh aturan panitia.

> [!IMPORTANT]
> **Wajib dibaca berpasangan:** Sebelum membuat atau memvalidasi paket submission apa pun, patuhi seluruh pagar anti-bug dan QA Gate di [`ATURAN_QA_ANTI_KESALAHAN.md`](file:///D:/Lomba/IMPHNEN/ATURAN_QA_ANTI_KESALAHAN.md).

---

## 1. Identitas Tim & Jadwal Resmi

| Field | Nilai Resmi |
| :--- | :--- |
| **Nama Tim (`team`)** | `MEKARA` |
| **Kontak Ketua (`contact`)** | `eralsadewa85@gmail.com` |
| **Waktu Kompetisi (24 Jam)** | **Minggu, 6 Desember 2026, pukul 00.01 – 23.59 WIB** |
| **Fase Audit & Klarifikasi** | **6 – 14 Desember 2026** (Pengumuman pemenang: **14 Desember 2026**) |
| **AI Wajib** | `deepseek/deepseek-v4.1-flash:uncensored` via `https://api.netraruntime.com/v1` (Playbook 5 Des 2026; tombol **"Dapetin API Key UNLIMITED selama 24 jam"** di `/hackaton-anti-judol/tim`, berlaku maks 6 Des 23.59 WIB) |
| **Lokasi API Key** | `D:\Lomba\IMPHNEN\toolkit\.env` → variabel `NETRA_API_KEY` (**RAHASIA**, dilarang commit/share) |

> [!CAUTION]
> **Semua paket di `toolkit/cases/` yang dibuat tanggal 5 Desember 2026 bersifat pra-lomba / latihan.** Tepat mulai **pukul 00.01 WIB (6 Desember 2026)** setelah `NETRA_API_KEY` diisi ke `.env`, paket wajib dijalankan ulang dengan `--with-ai --ask-ai` agar `found_at` tercatat segar (`<= 24 jam` di hari lomba) dan pemakaian API Netra tercatat resmi di dashboard panitia.

---

## 2. Aturan Resmi & Pasal Anti-Diskualifikasi (Handbook v1.0 & Deck Revisi)

Jika ada perbedaan antara situs dengan handbook, **`handbook-hackathon-303.pdf` yang berlaku**.

### 2.1 Yang Wajib Dipatuhi AI & Tim (Do)
1. **OSINT Pasif (Read-Only):** Seluruh pengumpulan bukti menggunakan HTTP GET/HEAD pasif, DNS, WHOIS/RDAP, TLS SAN, `crt.sh`, arsip web, Google Ad Library, Play Store/APK link publik, dan tangkapan layar tanpa memodifikasi DOM.
2. **Pemakaian AI Netra Wajib (Anti-DQ):**
   * Nol trafik API Netra di dashboard panitia = **tidak lengkap / DQ**.
   * Setiap submission wajib mencatat `"ai_used": ["deepseek/deepseek-v4.1-flash:uncensored via Netra (api.netraruntime.com)"]` di `claims.json` (wajib menyebut **`deepseek`**, jika tidak seluruh submission bernilai **0**) serta menjelaskan peran AI pada bagian Metode di `dossier.pdf`.
   * Zero data retention di Netra: aman mengirim teks bukti halaman publik.
3. **Verifikasi Mandiri Oleh AI & Tim:** Dilarang menyuruh AI menentukan skor akhir secara sepihak. Setiap `item_code`, kutipan teks, nomor rekening/e-wallet/QRIS, tracker ID, link redirect, dan `evidence_page` **wajib** dicek ulang terhadap bukti mentah (HTML/HTTP/DNS/PDF).
4. **Simpan Bukti Mentah:** Situs judol bisa mati sewaktu-waktu; seluruh `case_data.json` dan PNG screenshot harus tetap tersimpan lokal untuk bahan klarifikasi audit (`2x24 jam` jika ditanya panitia) maupun write-up Top 20 (`500–1500 kata`).

### 2.2 Larangan Keras (`[DQ]` = Diskualifikasi, `[KOREKSI]` = Poin Dicabut/Minus)
1. **HARAM menyentuh `.go.id` / `.mil.id`:** Jangan memindai, memprobe pasif, apalagi melaporkan domain `.go.id` atau `.mil.id` dalam bentuk apa pun. *(Sudah dipasang pagar otomatis di `osint_recon.py` & `validate_submission.py`.)*
2. **Dilarang mengedit DOM / screenshot `[KOREKSI]`:** Screenshot wajib menampilkan URL & timestamp asli tanpa suntingan isi halaman. Jangan menempel screenshot hasil pencarian Google seolah screenshot situs, dan jangan memakai 1 screenshot yang sama untuk domain berbeda.
3. **Dilarang mengklaim item tanpa bukti pada halaman PDF yang dirujuk `[KOREKSI]` / berulang `[DQ]`:** Jika `claims.json` menyebut `evidence_page: 10` untuk `ADS_REDIRECT`, maka bukti rantai redirect itu harus benar-benar tertulis/terlihat di halaman 10 PDF **dan** terbukti di respons situs.
4. **Dilarang memalsukan tiket abuse / aduan / status blokir `[DQ]`:** `Ref ID` pada `ACT_TICKET` / `ACT_ADUAN` / `ACT_ACK` harus nomor tiket asli dari laporan yang benar-benar terkirim.
5. **Dilarang melaporkan domain mati, parkir, blokir ISP (`Internet Positif`/`TrustPositif`), atau situs non-judol `[KOREKSI -2/temuan, 3x -> DQ]`.**
6. **Dilarang farming subdomain `[KOREKSI]`:** Banyak subdomain (`a.domain.com`, `b.domain.com`) dari satu operator hanya dihitung 1 klaster; kelompokkan ke domain terdaftar (`eTLD+1`).
7. **Dilarang membocorkan data pribadi sensitif `[KOREKSI]`:** Jangan pernah menaruh NIK, nomor HP korban, atau kredensial login bocor ke dossier/grup.
8. **Dilarang membocorkan `NETRA_API_KEY` ke luar tim atau repo publik `[DQ]`.**

---

## 3. Sistem Penilaian, Kuota & Strategi Menang

* **Cap 20 poin per klaster:** Total seluruh klaim dalam 1 klaster mentok `20`. *"Sudah 20 poin? Stop poles — pindah ke klaster baru!"*
* **Kuota Klaster / Operator Penuh (`1.0x`): 4 operator terbaik timmu otomatis dihitung penuh.** Operator ke-5 dan seterusnya bernilai **`0.5x`** (tetap sangat berguna untuk mendongkrak total poin karena kuota submission penuh sampai 60!).
* **Kuota Submission Penuh (`1.0x`): 60 submission pertama.** Mulai submission ke-61 bernilai **`0.5x`**.
* **Cooldown Submit (Playbook Peserta 5 Des 2026):** Jeda **5 menit** berlaku untuk **setiap kirim — baik submission baru maupun Update!** Selama hitung mundur 5 menit berjalan, tombol kirim di `/hackaton-anti-judol/submit` terkunci dan server menolak kiriman baru/update. Jadi kirim hanya paket yang sudah matang dan selalu baca **Preview** (jangan sampai muncul kotak `Diabaikan`) sebelum menekan tombol kirim!
* **Aturan Update Submission:** Maksimal **5 kali update** per `seed_domain` (`seed_domain` harus sama persis dengan submission lama; wajib mengunggah ulang kedua file `claims.json` + `dossier.pdf`). Update menimpa submission lama — versi terakhir yang dinilai.
* **Cara AI Panitia Menilai PDF:** AI membaca halaman `evidence_page` yang dirujuk **ditambah 1 halaman sebelum dan sesudahnya**. Jika halaman hampir tanpa teks (hanya gambar hasil scan), item berstatus *"Menunggu panitia"* (belum masuk skor sementara).
* **Domain Farm = 0 Poin & Satu Paket Pembayaran:** Seed baru dengan domain terdaftar (`eTLD+1`) yang sama (`a.slot123.xyz` lalu `b.slot123.xyz`) dihitung `0`; item pembayaran (`PAY_*`) hanya dihitung dari **paket terbaik saja**.
* **Aturan Atribusi & Duplikat:**
  * Poin klaster (`KLASTER_*`) diberikan ke pelapor **pertama** klaster tersebut.
  * Poin kedalaman & tindakan (`KLASTER_DOSSIER`, `KLASTER_10`, `PAY_*`, `ACT_*`) diberikan ke **paket bukti terbaik**.
  * Pelapor duplikat klaster mendapat **kredit konfirmasi `0.1x`** (maksimal 5 poin). Karena itu **hindari bentrok klaster sendiri** agar jatah 60 submission tidak terbuang.
* **Ketergantungan Kelas Klaim:**
  * **Poin `5` (`ACT_*`)** hanya sah jika submission memiliki minimal 1 item poin `1–4` yang valid.
  * Item berkelas **`JURI`** hanya dinilai jika submission memiliki minimal 1 item berkelas **`AUTO`** yang valid.
  * Milestone **`ACT_*`** tidak dijumlahkan — diambil **nilai tertinggi**.

---

## 4. Format Output Wajib (`claims.json` & `dossier.pdf`)

Setiap submission **wajib terdiri dari 1 `seed_domain`**, **`claims.json`** yang valid, dan **1 berkas `dossier.pdf`** (sesuai `contoh-claims (1).json` dan `contoh-submission.pdf`).

### 4.1 Skema Resmi `claims.json`
* `submission_id`: string unik, mis. `"SUB-000001"`
* `team`: `"MEKARA"`
* `seed_domain`: 1 domain huruf kecil, tanpa `https://`, tanpa `www.`, tanpa path/port (contoh: `"igamble247game.cc"`)
* `category_claim`: salah satu dari `"judol"`, `"penipuan"`, `"ilegal_lain"`, `"tidak_yakin"`
* `found_at`: ISO 8601 + zona waktu WIB, mis. `"2026-12-06T00:05:00+07:00"` (`<= 24 jam` sebelum submit)
* `claims`: array objek `{"item_code": "...", "evidence_page": <int>}` (maksimal **`40` item** dan ukuran `claims.json` maksimal **`64 KB`**; tambahkan `"ref_id": "..."` khusus untuk `ACT_TICKET` / `ACT_ADUAN` / `ACT_ACK`)
* `cluster_claim`: array string domain anggota klaster unik (`eTLD+1`) di luar `seed_domain`
* `tools_used`: daftar alat yang dipakai (mis. `["python-requests", "dnspython", "rdap.org", "crt.sh", "headless-chromium"]`)
* `ai_used`: `["deepseek/deepseek-v4.1-flash:uncensored via Netra (api.netraruntime.com)"]` (wajib menyebut **`deepseek`**!)
* `contact`: `"eralsadewa85@gmail.com"`

Contoh resmi panitia ([contoh-claims (1).json](file:///D:/Lomba/IMPHNEN/contoh-claims%20(1).json)):
```json
{
  "submission_id": "SUB-000123",
  "team": "Garuda Null",
  "seed_domain": "contoh-slot123.xyz",
  "category_claim": "judol",
  "found_at": "2026-12-05T14:20:00+07:00",
  "claims": [
    {"item_code": "EVID_BASIC", "evidence_page": 3},
    {"item_code": "LINK_ALT", "evidence_page": 4},
    {"item_code": "KLASTER_SIG2", "evidence_page": 5},
    {"item_code": "KLASTER_3", "evidence_page": 5},
    {"item_code": "PAY_BANK", "evidence_page": 6},
    {"item_code": "ADS_NETWORK", "evidence_page": 7},
    {"item_code": "ACT_TICKET", "evidence_page": 9, "ref_id": "HS-2291-XYZ"}
  ],
  "cluster_claim": ["slot123-login.com", "slot123-rtp.net", "hoki123-slot.com"],
  "tools_used": ["curl", "crt.sh", "urlscan.io", "Google Ad Library"],
  "ai_used": ["deepseek/deepseek-v4.1-flash:uncensored via api.netra.sh"],
  "contact": "ketua@example.com"
}
```

### 4.2 Ketentuan Teknis `dossier.pdf`
* **1 file PDF per submission**, ukuran **maksimal `25 MB`**.
* **Wajib punya text layer** (dirender dari HTML ke PDF lewat Edge/Chrome headless; bukan PDF gambar tempelan tanpa teks!).
* **Sinkronisasi halaman bukti:** Nomor `evidence_page` di `claims.json` harus persis menunjuk halaman fisik PDF yang memuat bukti tersebut. *(Gunakan `dossier_builder.py` yang menjalankan 2-pass page detection secara otomatis.)*
* **Struktur halaman sesuai Lampiran D (sudah dipakai `dossier_builder.py`):**
  1. Sampul: metadata tim `MEKARA`, kontak `eralsadewa85@gmail.com`, `seed_domain`, `category_claim`, `found_at`, ringkasan, penjelasan metode + AI Netra, tabel daftar klaim & skor, pernyataan integritas.
  2. `[SEC:CLAIMS]` — Blok JSON `claims.json` disalin persis.
  3. `[SEC:ACTIVE]` — URL final, status HTTP, SHA-256 body, DNS A/NS, RDAP registrar & email abuse, favicon `mmh3`, **screenshot beranda ber-timestamp & URL** (menyatu di halaman ini), serta HTTP response headers.
  4. `[SEC:JUDOL]` — Judul halaman, kata kunci judol terdeteksi, kutipan verbatim.
  5. `[SEC:CLUSTER]` — TLS SAN, `crt.sh`, link alternatif/mirror, tabel domain anggota klaster (`eTLD+1`) beserta kelas sinyal independennya (`>= 2` kelas independen; **hindari** `ns_pair`/`shared_ip`/`asn` sebagai bukti tunggal!).
  6. `[SEC:PAY]` — Tabel instrumen pembayaran publik + screenshot halaman `/deposit` (jika ada). **Perhatian:** Jika `/deposit` mengharuskan login untuk melihat nomor/nama rekening (seperti pada `igamble247game.cc`), **jangan** mengklaim `PAY_BANK`!
  7. `[SEC:ADS]` — GA/GTM/AdSense/Meta Pixel/pelacak afiliasi, rantai redirect (`ads_redirect_hops`), link APK/Play Store, serta klaim legal (`copyright`, `18+`, ToS/lisensi).
  8. `[SEC:ACTION]` — Tabel tiket abuse/aduan (`Ref ID`) + baseline status situs saat submit.

### 4.3 Daftar Resmi `item_code` (Lampiran A Handbook)
* **A.1 Bukti Dasar:** `EVID_BASIC` (1, AUTO), `EVID_ACTIVE` (1, AUTO), `EVID_KEYWORD` (1, AUTO), `EVID_FINGERPRINT` (1, AUTO), `LINK_ALT` (2, AUTO)
* **A.2 Klaster:** `KLASTER_SIG1` (1, AUTO), `KLASTER_SIG2` (2, AUTO), `KLASTER_3` (3, AUTO), `KLASTER_10` (3, AUTO), `KLASTER_DOSSIER` (3, SEMI)
* **A.3 Akses Dalam (pasif saja, tanpa aksi destruktif):** `DEEP_DIRLIST` (2, AUTO), `DEEP_SOURCEMAP` (2, AUTO), `DEEP_GIT` (3, AUTO), `DEEP_LOG` (3, AUTO), `DEEP_ENV` (3, AUTO), `DEEP_PMA` (3, SEMI), `DEEP_SQL` (3, AUTO), `DEEP_SOURCE` (3, SEMI), `DEEP_DATA` (4, SEMI), `DEEP_WRITE` (4, SEMI)
* **A.4 Uang, Iklan & Legal:** `LEGAL_CLAIM` (2, AUTO), `LEGAL_INCONSISTENT` (3, SEMI), `ADS_NETWORK` (3, AUTO), `ADS_REDIRECT` (3, AUTO, <=5 hop), `ADS_AUDIT` (3, AUTO), `ADS_STORE` (3, AUTO), `PAY_BANK` (4, SEMI), `PAY_EWALLET` (4, SEMI), `PAY_QRIS` (4, SEMI), `PAY_VA` (4, AUTO), `PAY_MAP` (4, SEMI), `PAY_DOSSIER` (4, JURI)
* **A.5 Tindakan (Milestone — diambil tertinggi):** `ACT_TICKET` (3, SEMI, `ref_id`), `ACT_ADUAN` (3, SEMI, `ref_id`), `ACT_ACK` (4, SEMI, `ref_id`), `ACT_AD` (5, JURI), `ACT_NXDOMAIN` (5, AUTO), `ACT_BLOCK` (5, AUTO), `ACT_MULTIRAIL` (5, SEMI), `ACT_FULL` (5, JURI)

---

## 5. Peta Workspace, Toolkit & Sumber Data Tim MEKARA

### 5.1 Skrip Siap Pakai di `D:\Lomba\IMPHNEN\toolkit\`
*(Catatan lingkungan: Windows PowerShell 5.1 — gunakan `;` dan `$LASTEXITCODE`, **jangan** pakai `&&`! Jalankan proses berat/browser secara **berurutan 1 per 1** agar laptop tidak lag.)*

* `osint_recon.py`: Pengumpul OSINT pasif + screenshot ber-timestamp + proteksi `.go.id`/`.mil.id` + blokir/parkir guard + panggilan Netra (`--with-ai`).
* `dossier_builder.py`: Pembangun 2-pass `dossier.pdf` (text layer + screenshot menyatu di `[SEC:ACTIVE]` + `ads_redirect_hops` + `affiliate_trackers`) & `claims.json`.
* `validate_submission.py`: Validator deterministik Lampiran C + tinjauan konsistensi pra-audit via Netra (`--ask-ai`).
* `build_submissions.py`: Runner berurutan 1-per-1 untuk memproses target unik dari `build/links.json` (dedup klaster otomatis).
* `screen_links.py` & `netra_client.py` & `constants.py`: Screener HTTP + klien resmi Netra (`logs/netra_usage.jsonl` + retry 429 + limiter 25 RPM).

> [!IMPORTANT]
> **Keamanan Git:** Repo `toolkit/` sudah di-set **Private** dan `.gitignore` memblokir `.env`, `cases/`, `logs/`, `targets.csv`, `*.pdf`, `*.png`. **Jangan pernah** memakai `git add -f` pada `.env` atau data hasil temuan `cases/`/`build/`.

### 5.2 Aset Data Saat Ini
1. **Dokumen Resmi Panitia (`D:\Lomba\IMPHNEN\`):**
   * `handbook-hackathon-303.pdf`, `Deck Hackathon 303 (revisi).pptx`, `contoh-submission.pdf`, `contoh-claims (1).json`, `Video Penjelasan\video penjelasan lomba.mp4`.
2. **12 Paket Klaster Unik Siap di `D:\Lomba\IMPHNEN\toolkit\cases\`** (semua sudah memakai `team="MEKARA"`, `contact="eralsadewa85@gmail.com"`, dan lulus validasi deterministik Lampiran C):
   * **Klaster Prioritas Utama (`19–20/20`):**
     * `SUB-000001` — `igamble247game.cc` (`25 mentah -> 20/20`, 10 domain) → `cases\igamble247\igamble247_latihan_lengkap`
     * `SUB-000002` — `kofitoto88mm.site` (`22 mentah -> 20/20`, 12 domain) → `cases\kofitoto88mm\kofitoto88mm.site_20261205_164842`
     * `SUB-000003` — `kingjr99indo.online` (`20 mentah -> 20/20`, 4 domain) → `cases\kingjr99indo\kingjr99indo.online_20261205_161030`
     * `SUB-000004` — `lc014.terbit128.live` (`19 mentah -> 19/20`, 3 domain) → `cases\terbit128\terbit128_latihan_lengkap`
     * `SUB-000013` — `citibet88sui.site` (`19 mentah -> 19/20`, 8 domain) → `cases\citibet88sui\citibet88sui.site_20261205_202734` *(cadangan utama / siap tukar slot #4)*
   * **Klaster Cadangan Siap (`3–13/20`):**
     * `SUB-000005` `airbet88pastijackpot11.xyz` (`13/20` — *PERINGATAN: berbagi GA `G-T9MGEMJYS7` dengan `SUB-000013` `citibet88sui.site`; pilih `citibet88sui.site` yang 19/20, jangan submit dua-duanya tanpa verifikasi terpisah*), `SUB-000006` `a.acep777.com` (`11/20`), `SUB-000007` `nagatoto88.baby` (`11/20`), `SUB-000008` `salsa18nice.com` (`9/20` — *PERINGATAN: berbagi GA `G-4J67Q8JM32` & GTM `GTM-N887RCZ3` dengan `SUB-000004` `lc014.terbit128.live`; utamakan `terbit128` 19/20*), `SUB-000009` `gading389.space` (`8/20`), `SUB-000010` `t6g7.rosereports.com` (`8/20` — *periksa ulang saat hari-H karena ukuran screenshot awal kecil ~9,7 KB*), `SUB-000011` `eraplay88gg.com` (`3/20`).
3. **Kandidat Baru & Hasil Triage (`D:\Lomba\IMPHNEN\build\`):**
   * `build\links.json` + `build\hasil_links_triage.csv` + `build\cluster_map.json`: **60 kandidat klaster unik** (`54` di antaranya belum digenerate PDF-nya).
   * **`build\hasil_filter_judol_indo.csv`**: **`924` domain unik aktif (`HTTP 200`), khusus judol Indonesia, sudah dideduplikasi ketat** (`28` dari `opung anjink.txt`, `233` dari `my_fresh_targets.txt`, `663` dari `backup_platform_targets.txt` `*.pages.dev`). Target teratasnya sudah memiliki tracker & APK siap gali klaster (mis. `stasiunplay.live`, `mainb88.xyz`, `88visa.space`, `dadu4dtogel.com`, `mabcafe.com`, `slotunited-id.xyz`, `ketuaslotnusantara.com`, `menujusukses.vip`, `huypizzaspeed.com`, `login.aauw-il.org`).
   * **`build\report\duplikat_klaster_dihapus.csv`** (`131` domain yang terdeteksi satu klaster/duplikat tracker/APK/judul) & `build\report\arsip_duplikat_cases\` (`salsa18nice.com` salinan lama). **JANGAN** jadikan daftar di `report/` sebagai klaster terpisah — pakai hanya sebagai bukti mirror pendamping saat menggali klaster utamanya!

---

## 6. Instruksi Eksekusi Step-by-Step untuk AI (Saat Menerima File Ini di Hari-H)

Jika user mengirimkan file `.md` ini beserta file contoh `dossier.pdf` / `claims.json`, ikuti urutan kerja ini secara ketat:

### Langkah 0 — Cek Lingkungan & API Key (`00.01 WIB`)
1. Pastikan `D:\Lomba\IMPHNEN\toolkit\.env` sudah berisi `NETRA_API_KEY`. Jangan pernah mencetak isi key ke layar atau menyimpannya di luar `.env`.
2. Pastikan jam sistem berada di **6 Desember 2026 (>= 00.01 WIB)**.

### Langkah 1 — Segarkan 5 Klaster Utama dengan Netra AI (`00.01 – 00.25 WIB`)
1. Untuk masing-masing dari 5 klaster teratas (`igamble247game.cc`, `kofitoto88mm.site`, `kingjr99indo.online`, `lc014.terbit128.live`, `citibet88sui.site`), jalankan ulang `osint_recon.py` dengan `--with-ai` (atau pakai `build_submissions.py`), bangun ulang `dossier.pdf` + `claims.json` memakai `override.json` yang sudah ada di folder masing-masing dengan `--team "MEKARA" --contact "eralsadewa85@gmail.com"`, lalu validasi dengan `validate_submission.py --ask-ai`.
2. Pastikan **semua 5 paket lolos 0 error** (`found_at` tanggal 6 Des 2026, `logs/netra_usage.jsonl` terisi, `text layer` lengkap, dan tiap `evidence_page` sesuai bukti).
3. Berikan ke user berurutan untuk disubmit per jeda 5 menit (`00.01`, `00.06`, `00.11`, `00.16` untuk **4 Klaster Utama = target ~79–80 poin penuh `1.0x`**).

### Langkah 2 — Produksi Sisa Kuota 60 Submission Penuh (`1.0x`)
1. Jalankan pemrosesan **berurutan 1-per-1** terhadap sisa klaster unik di `build/links.json` (`54` klaster):
   ```powershell
   python -u D:\Lomba\IMPHNEN\toolkit\build_submissions.py --limit 10 --with-ai --ask-ai --team "MEKARA" --contact "eralsadewa85@gmail.com"
   ```
   *(Naikkan/ulang per batch 10 atau `--limit 0`, sambil cek setiap hasil dengan `validate_submission.py`.)*
2. Setelah itu (atau sambil memperkaya skor klaster cadangan), gali target baru terbaik dari **`D:\Lomba\IMPHNEN\build\hasil_filter_judol_indo.csv`**:
   * **Prioritas #1:** Domain mandiri dari `my_fresh_targets.txt` & `opung anjink.txt` yang kolom `trackers` **dan** `apk_urls`-nya terisi (mis. baris `1–15`: `stasiunplay.live`, `mainb88.xyz`, `88visa.space`, `dadu4dtogel.com`, `mabcafe.com`, `slotunited-id.xyz`, `ketuaslotnusantara.com`, `menujusukses.vip`, `huypizzaspeed.com`, dst.).
   * **Prioritas #2:** Sebelum membuat submission baru dari CSV, cek silang `trackers`, `apk_urls`, `favicon_mmh3`, dan `eTLD+1` terhadap seluruh paket yang sudah dibuat di `cases/` serta arsip di `build/report/duplikat_klaster_dihapus.csv` (yang justru bisa kamu pakai untuk menemukan anggota klaster/mirror tambahan seperti `mainbolaasia.cam` + `sgpbola88.org` untuk klaster `mainb88.xyz` `BOLA88`, atau `visa150mu.in` + `visa88zeus.net` untuk `88visa.space` `VISABET88`!).
   * **Hindari** membuang jatah 60 submission awal pada subdomain `.pages.dev` tipis (`3–6` poin) sebelum domain mandiri berpoin `>= 10–20` habis digarap!

### Langkah 3 — Jalur VIP *Update Bukti* (`0 Menit Cooldown`)
* Untuk klaster yang sudah disubmit tetapi skornya masih `< 20/20` (atau ingin menambah perlindungan anti-koreksi), kirim laporan abuse resmi ke registrar/CDN/Komdigi melalui kanal sah, lalu masukkan `ref_id` asli ke `actions` di `override.json`, rebuild PDF + `claims.json`, validasi ulang, dan unggah lewat **Update Bukti** (maksimal 5x per kasus).

### Langkah 4 — Checklist Verifikasi Akhir Sebelum Menyerahkan Paket ke User
Sebelum mengatakan sebuah submission siap dikirim, AI **wajib** memastikan:
- [ ] Domain aktif `HTTP 200` (bukan blokir/parkir/mati, dan **bukan** `.go.id`/`.mil.id`).
- [ ] `team == "MEKARA"`, `contact == "eralsadewa85@gmail.com"`, `found_at` WIB `<= 24 jam`.
- [ ] `ai_used` menyebut `deepseek/deepseek-v4.1-flash:uncensored via api.netra.sh` **dan** panggilan API Netra benar-benar dieksekusi (`logs/netra_usage.jsonl` bertambah).
- [ ] `validate_submission.py --ask-ai` lulus tanpa error, `0` halaman PDF tanpa text layer, dan setiap `item_code` benar-benar ada buktinya di nomor halaman `evidence_page` yang tercantum.
- [ ] Tidak duplikat `eTLD+1` / klaster dengan submission tim MEKARA yang lain.
