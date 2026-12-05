# MASTER PLAYBOOK & EXECUTION SPEC AI — HACKATHON 303 (TIM MEKARA)

> **Instruksi Sistem untuk AI Agent (Netra DeepSeek Uncensored & AI Analisis Lain):** Baca seluruh dokumen ini sebelum menjalankan perintah, riset, analisis, atau pembuatan paket submission apa pun. Dokumen ini adalah **Single Source of Truth (SSOT)** resmi **Tim MEKARA** untuk **Hackathon 303 — Berantas Web Ilegal di Indo**. Prinsip utama kompetisi: yang dinilai **BUKAN jumlah URL**, melainkan **kualitas bukti pasif yang dapat direproduksi (*reproducible*)** untuk menindak situs ilegal di Indonesia.

> **Peringatan Kritis Pra-Lomba:** Seluruh paket di folder latihan (`cases/`) yang dibuat pada 5 Desember 2026 bersifat uji coba pra-lomba. Tepat mulai **Minggu, 6 Desember 2026 pukul 00.01 WIB**, setelah `NETRA_API_KEY` diisi ke `.env`, seluruh paket prioritas **wajib dijalankan ulang** dengan API Netra aktif agar `found_at` tercatat segar (`<= 24 jam`) dan trafik API Netra terekam resmi di dashboard panitia.

## 1. Identitas Tim, Jadwal Resmi & Kewajiban Kompetisi

Jika terjadi perbedaan antara informasi situs dengan buku panduan, **`handbook-hackathon-303.pdf` yang berlaku** (untuk jadwal jendela submit 24 jam, ikuti **Deck Revisi** dan pengumuman resmi terakhir di grup WA/email ketua).

| Parameter | Ketentuan Resmi |
| :--- | :--- |
| **Kompetisi** | IMPHNEN × AMD × Netra Runtime — Hackathon 303: Berantas Web Ilegal di Indo |
| **Nama Tim (`team`)** | `MEKARA` |
| **Kontak Ketua (`contact`)** | `eralsadewa85@gmail.com` |
| **Jendela Submit (24 Jam)** | **Minggu, 6 Desember 2026, pukul 00.01 – 23.59 WIB** (online, tanpa perpanjangan) |
| **Jeda Submit (Cooldown)** | **5 menit** antar-submission domain baru per tim |
| **Jalur VIP *Update Bukti*** | **0 menit cooldown**, maksimal **5× per submission** (submit ulang domain sama bersifat idempoten) |
| **Kuota Volume Penuh** | Submission **#1 s.d. #60** bernilai **`1,0×`**; submission **#61 dst** bernilai **`0,5×`** |
| **Fase Audit & Klarifikasi** | **6 – 14 Desember 2026** terhadap 50 submission teratas (+ slot *wildcard*) |
| **SLA Respons Audit** | Wajib membalas email/WA panitia dalam **2×24 jam** — tidak merespons berujung **`[DQ]`** |
| **Pengumuman Pemenang** | **14 Desember 2026, 00.00 WIB** |
| **Kewajiban Top 20** | Dalam **3×24 jam** pasca-pengumuman wajib menyerahkan: (1) Daftar tools & versi, (2) *Write-up* 500–1500 kata, (3) Feedback penyelenggaraan |

## 2. Kewajiban Penggunaan AI Netra Runtime (Anti-Diskualifikasi)

Penggunaan **DeepSeek Uncensored via Netra** adalah **syarat wajib**. Trafik Netra `0` di dashboard panitia dianggap tidak lengkap dan berakibat **diskualifikasi (`[DQ]`)**.

- **Endpoint (OpenAI-compatible):** `https://api.netra.sh/v1`
- **Model Wajib:** `deepseek/deepseek-v4.1-flash:uncensored`
- **Nilai `ai_used` Wajib di `claims.json`:** `["deepseek/deepseek-v4.1-flash:uncensored via api.netra.sh"]` (wajib berupa array string).
- **Batas Rate Limit:** Maksimal **30 RPM** per API key. Jaga operasional di **≤25 RPM** (via LiteLLM Proxy atau rate-limiter lokal). Respons HTTP `429` **bukan penalti** — lakukan *backoff/retry* atau fallback sementara hanya saat terkena `429`.
- **Privasi & Keamanan Kunci:** Netra menerapkan *zero data retention* sehingga aman untuk analisis teks halaman publik (tetap dilarang mengirim PII korban). `NETRA_API_KEY` bersifat **RAHASIA** — dilarang keras mencetaknya ke log publik, membagikannya ke luar tim, atau melakukan commit ke repositori (`[DQ]`).
- **Bukti Pemakaian Wajib:**
  1. Jalankan analisis, ekstraksi teks, ringkasan dossier, dan validasi pra-audit melalui API Netra selama lomba (`logs/netra_usage.jsonl` terisi).
  2. Cantumkan string model resmi di field `ai_used` pada `claims.json`.
  3. Jelaskan peran konkret AI pada bagian **Metode / Pernyataan Integritas** di `dossier.pdf` (mis. klasifikasi kategori, ekstraksi field dari HTML kotor, pengelompokan pola klaster, dan tinjauan konsistensi pra-audit).
- **Larangan Delegasi Skor ke AI:** Dilarang menyuruh AI menentukan skor akhir secara sepihak atau menerima klaim AI tanpa verifikasi terhadap bukti mentah (HTTP/HTML/DNS/WHOIS/screenshot). *"Model bilang judol" bukan bukti.*

## 3. Guardrail Keras: OSINT Pasif Ketat & Pasal Anti-DQ / Anti-Koreksi

Tim MEKARA menerapkan kebijakan **100% OSINT Pasif & Read-Only Ketat**. AI Agent **WAJIB** mematuhi aturan berikut tanpa pengecualian:

### 3.1 Yang Wajib Dipatuhi (Do)
1. **100% Pasif & Read-Only:** Pengumpulan bukti hanya boleh melalui HTTP GET/HEAD pasif, DNS, WHOIS/RDAP, TLS SAN (`crt.sh`), arsip web (`urlscan.io`, Shodan pasif), Google Ad Library, tautan APK/Play Store publik, dan screenshot tanpa memodifikasi DOM.
2. **Normalisasi `seed_domain`:** 1 submission = 1 `seed_domain` utama — huruf kecil, tanpa `http(s)://`, tanpa `www.`, tanpa path, tanpa port (contoh: `igamble247game.cc`).
3. **Validitas Waktu (`found_at`):** Format ISO 8601 zona WIB (`YYYY-MM-DDTHH:MM:SS+07:00`), usia temuan **tidak boleh lebih dari 24 jam** dari waktu submit.
4. **Simpan Seluruh Bukti Mentah:** Simpan HTML, header, DNS/WHOIS, `case_data.json`, dan PNG resolusi penuh di folder lokal (`raw/` & `screenshots/`) sebagai cadangan audit (`2×24 jam`) dan bahan *write-up* Top 20.

### 3.2 Larangan Keras (`[DQ]` = Diskualifikasi, `[KOREKSI]` = Poin Dicabut/Minus)
1. **HARAM menyentuh situs pemerintah, militer, atau pendidikan (`[DQ]`):** Dilarang keras memprobe, memindai, atau melaporkan domain `.go.id`, `.mil.id`, `.gov`, `.mil`, `.ac.id`, `.edu`, serta IP privat/loopback dalam bentuk apa pun.
2. **DILARANG TOTAL melakukan pemindaian aktif dan seluruh klaim `DEEP_*` (Kebijakan Ketat Tim MEKARA):** Dilarang melakukan *port scanning*, *fuzzing*, *brute-force* direktori, probing endpoint sensitif (`/.env`, `/.git`, `/storage/logs`, phpMyAdmin, backup `.sql`), eksploitasi, deface, DDoS, **dan khususnya `DEEP_WRITE`** (meski dikembalikan lagi). Risiko hukum (*take your own risk*) dan risiko kebocoran kredensial tidak sepadan karena target poin mentah `24–32+` tetap tercapai 100% secara pasif murni.
3. **Dilarang melaporkan domain mati, parkir, blokir ISP (`Internet Positif`/`TrustPositif`), atau situs non-ilegal (`[KOREKSI -2/temuan, 3× -> DQ]`):** Fokus utama tim adalah `judol`; skema resmi menerima `"judol"`, `"penipuan"`, `"ilegal_lain"`, atau `"tidak_yakin"` (jika ragu, pilih `"tidak_yakin"` daripada salah tuduh).
4. **Dilarang mengarang bukti atau memalsukan tiket (`[DQ]`):** Dilarang keras memalsukan `ref_id` tiket abuse/aduan, rantai redirect, ID pelacak, atau status blokir (`ACT_NXDOMAIN`/`ACT_BLOCK`).
5. **Dilarang mengedit DOM atau memanipulasi screenshot (`[KOREKSI]`):** Screenshot wajib memperlihatkan bar URL & jam WIB asli tanpa suntingan isi halaman. Dilarang memakai screenshot hasil pencarian Google seolah screenshot situs, memakai ulang screenshot yang sama untuk domain berbeda, atau mendaur ulang satu PDF untuk beberapa submission.
6. **Dilarang mengklaim item tanpa bukti di halaman PDF yang dirujuk (`[KOREKSI]` / berulang `[DQ]`):** Setiap `item_code` di `claims.json` wajib cocok 1-to-1 dengan bukti nyata di halaman `evidence_page` pada `dossier.pdf`.
7. **Dilarang *farming* subdomain (`[KOREKSI]`):** Jangan memecah banyak subdomain (`a.domain.com`, `b.domain.com`) atau mirror dari satu operator menjadi submission terpisah; wajib deduplikasi ke `eTLD+1`.
8. **Dilarang menggunakan sinyal lemah sebagai bukti tunggal klaster (`[KOREKSI]`):** `ns_pair`, `shared_ip` (IP CDN bersama), atau `asn` tidak diterima sebagai bukti klaster berdiri sendiri — klaster wajib dibuktikan oleh **≥2 kelas sinyal independen**.
9. **Dilarang membocorkan PII sensitif korban (`[KOREKSI]`):** Dilarang mencantumkan NIK, nomor HP korban, atau kredensial pengguna bocor ke dossier. *(Catatan: Nomor & nama rekening/e-wallet/QRIS milik operator yang terpampang publik di halaman `/deposit` tanpa login bukan PII korban dan memang wajib didokumentasikan.)*

## 4. Sistem Poin, 6 Lapis Verifikasi & Strategi Hybrid Adaptif 3 Tahap

### 4.1 Aturan Matematis Skor
- **Skala Poin:** 1–5 poin per `item_code`.
- **Cap Klaster:** Maksimal **20 poin efektif per klaster** (poin mentah `24–32+` tetap berguna sebagai bantalan jika ada 1–2 item gugur saat audit).
- **Pengali Klaster:** **4 klaster pertama** dihitung **`1,0×`** (maks. `4 × 20 = 80 poin`). Klaster **ke-5 dst** dihitung **`0,5×`**.
- **Pengali Kuota Submission:** Submission **#1 s.d. #60** dihitung **`1,0×`**; submission **#61 dst** dihitung **`0,5×`**.
- **Syarat Berjenjang:**
  - Item kelas **`JURI`** hanya dinilai jika submission memiliki minimal **1 item `AUTO` yang valid**.
  - Item **poin `5`** hanya sah jika submission yang sama memiliki minimal **1 item poin `1–4` yang valid**.
  - Item tindakan (**`ACT_*`**) bersifat milestone dan **tidak dijumlahkan** — hanya diambil **1 nilai tertinggi**.
- **Atribusi & Rebutan Klaster Antar Tim:**
  - Pelapor pertama mendapat poin klaster (`KLASTER_*`).
  - Paket bukti terbaik mendapat poin kedalaman & tindakan (`KLASTER_DOSSIER`, `KLASTER_10`, `PAY_*`, `ACT_*`).
  - Pelapor kedua dst pada klaster yang sama hanya mendapat kredit konfirmasi **`0,1×`** (maks. 5 poin). Hindari bentrok klaster internal agar kuota 60 submission tidak terbuang.

### 4.2 6 Lapis Verifikasi Panitia (Standar Lolos Audit)
Anggap setiap klaim diperiksa oleh bot dan juri skeptis melalui 6 lapis:
1. **Pengambilan ulang mandiri:** Bot panitia melakukan fetch ulang domain, halaman `/deposit`, DNS, sertifikat TLS, dan favicon.
2. **Pencocokan 1-to-1:** Setiap `item_code` dicocokkan langsung dengan `evidence_page` di `dossier.pdf` dan hasil fetch mandiri.
3. **Uji kutipan verbatim:** Kutipan teks pada `[SEC:JUDOL]` harus benar-benar eksis di respons HTML mentah.
4. **Independensi sinyal klaster:** Wajib **≥2 kelas sinyal independen** (mis. `favicon mmh3` + `tracker GA/GTM` + `TLS SAN` + `APK hash`).
5. **Pemeriksaan silang antar-submission:** Duplikasi screenshot, PDF, atau klaster terdeteksi otomatis.
6. **Verifikasi efek (Poin 5):** Dibandingkan langsung dengan **baseline awal** yang dicatat saat submit di `[SEC:ACTION]`.

### 4.3 Strategi Eksekusi 3 Tahap Tim MEKARA (Hybrid Adaptif)

1. **Tahap 1 — Submit #1 s.d. #4 (Kunci 4 Klaster Utama `1,0×` = Target 80 Poin):**
   - Prioritaskan **4 klaster terkuat** untuk mengunci posisi **Pelapor Pertama** dan jatah penuh `4 × 20 = 80 poin`.
   - Targetkan **24–32+ poin mentah secara 100% pasif** (kombinasi `AUTO` pasif murni `22–26` poin + `KLASTER_DOSSIER` `3` + `PAY_*` publik + `ACT_*` `3–5`) sebagai bantalan audit.
   - Begitu paket inti valid (`>= 19–20/20` atau `AUTO` + `KLASTER_3` solid), segera submit sesuai cooldown 5 menit (`00.01`, `00.06`, `00.11`, `00.16` WIB). Susulkan sisa mirror (`KLASTER_10`), bukti pembayaran publik, dan tiket abuse (`ref_id`) melalui **Update Bukti 5× (0 menit cooldown)**.
2. **Tahap 2 — Submit #5 (Kalibrasi Transparan Backend) & Pemenuhan Kuota #5 s.d. #60:**
   - Siapkan antrean **Non-Klaster** dan **Klaster Baru** secara berdampingan sejak awal.
   - Pada **submit ke-5**, kirim **1 domain Non-Klaster** (`"cluster_claim": []`, tanpa `KLASTER_*`, fokus item `AUTO` non-klaster `10–14+` poin) dan cek skor sementara yang tampil transparan di dashboard panitia:
     - **Skenario A (Non-Klaster lolos `1,0×`):** Langsung gas mode **Non-Klaster** untuk memenuhi sisa kuota 60 submission dengan domain mandiri berpoin tinggi (`10–14+` poin per submit).
     - **Skenario B (Non-Klaster tetap kena `0,5×`):** Uji pula pada klaster ke-5 apakah rumus backend memakai `min(raw, 20) × 0,5` (maks. 10 poin) atau `raw × 0,5` (mis. `32 × 0,5 = 16 poin`). Jika dihitung dari poin mentah (`raw × 0,5`), kejar poin mentah setinggi mungkin (`32+`) secara pasif di setiap klaster berikutnya.
   - **Prioritas Kualitas Target:** Jangan habiskan kuota 60 submission awal pada subdomain `.pages.dev` tipis (`3–6` poin) sebelum seluruh domain mandiri berpoin tinggi (`>= 10–20` poin) selesai digarap.
3. **Tahap 3 — Submit #61 dst (`0,5×`):**
   - Setelah kuota 60 submission penuh terisi, bebas lanjutkan pengumpulan target baru yang bersih dan terverifikasi untuk menambah margin skor.

## 5. Katalog Resmi `item_code` (Lampiran A Handbook — 100% Baku)

Gunakan **kode persis** di bawah ini. **Dilarang keras** memakai singkatan non-resmi (seperti `ACT_ABUSE` atau `PAY_METHOD`) karena mesin panitia akan menolaknya.

### 5.1 A.1 Bukti Dasar (Pasif)

| `item_code` | Poin | Kelas | Dasar Klaim & Bukti Wajib | Tag Seksi PDF |
| :--- | :---: | :---: | :--- | :--- |
| `EVID_BASIC` | 1 | `AUTO` | Domain aktif, screenshot ber-timestamp (URL + jam WIB), ringkasan | `[SEC:ACTIVE]` |
| `EVID_ACTIVE` | 1 | `AUTO` | Bukti aktif saat diperiksa: HTTP header ringkas, IP, ASN, `SHA-256` body, arsip | `[SEC:ACTIVE]` |
| `EVID_KEYWORD` | 1 | `AUTO` | Elemen judol terverifikasi: kata kunci, RTP, deposit/WD, bonus, pasaran | `[SEC:JUDOL]` |
| `EVID_FINGERPRINT` | 1 | `AUTO` | Framework, tema/vendor, hosting, registrar, CDN, **`Favicon mmh3`** | `[SEC:ACTIVE]` |
| `LINK_ALT` | 2 | `AUTO` | Halaman link alternatif dengan `>=2` mirror aktif | `[SEC:CLUSTER]` |

### 5.2 A.2 Klaster (Pasif)

| `item_code` | Poin | Kelas | Dasar Klaim & Bukti Wajib | Tag Seksi PDF |
| :--- | :---: | :---: | :--- | :--- |
| `KLASTER_SIG1` | 1 | `AUTO` | Satu sinyal klaster (favicon/tracker/cert/APK/pola seri) | `[SEC:CLUSTER]` |
| `KLASTER_SIG2` | 2 | `AUTO` | `>=2` sinyal dari `>=2` kelas independen | `[SEC:CLUSTER]` |
| `KLASTER_3` | 3 | `AUTO` | `>=3` domain `eTLD+1` dengan `>=2` kelas sinyal independen, dedup rapi | `[SEC:CLUSTER]` |
| `KLASTER_10` | 3 | `AUTO` | `>=10` domain `eTLD+1` terverifikasi dalam 1 klaster | `[SEC:CLUSTER]` |
| `KLASTER_DOSSIER` | 3 | `SEMI` | Timeline rotasi domain, peta jaringan, arsip lengkap | `[SEC:CLUSTER]` |

### 5.3 A.3 Akses Lebih Dalam (`DEEP_*`) — NONAKTIF / DILARANG TIM MEKARA

> **Kebijakan Mutlak:** Meskipun `DEEP_DIRLIST`, `DEEP_SOURCEMAP`, `DEEP_GIT`, `DEEP_LOG`, `DEEP_ENV`, `DEEP_PMA`, `DEEP_SQL`, `DEEP_SOURCE`, `DEEP_DATA`, dan `DEEP_WRITE` tercantum di Lampiran A Handbook, **AI Agent DILARANG melakukan probing atau mengajukan seluruh kode `DEEP_*`** demi kepatuhan OSINT pasif ketat, keamanan hukum (*take your own risk*), dan integritas data.

### 5.4 A.4 Uang, Iklan & Legal (Pasif — Tanpa Login)

| `item_code` | Poin | Kelas | Dasar Klaim & Bukti Wajib | Tag Seksi PDF |
| :--- | :---: | :---: | :--- | :--- |
| `LEGAL_CLAIM` | 2 | `AUTO` | Klaim lisensi, ToS, badge 18+, Copyright / kontak resmi didokumentasikan | `[SEC:ADS]` |
| `LEGAL_INCONSISTENT` | 3 | `SEMI` | Inkonsistensi klaim terbukti (lisensi palsu, entitas/alamat fiktif) | `[SEC:ADS]` |
| `ADS_NETWORK` | 3 | `AUTO` | Ad network / AdSense / Meta ad teridentifikasi | `[SEC:ADS]` |
| `ADS_REDIRECT` | 3 | `AUTO` | Rantai redirect iklan/bio ke mirror nyata (`>=2 hop`, `<=5 hop`) | `[SEC:ADS]` |
| `ADS_AUDIT` | 3 | `AUTO` | Audit pelacak lengkap: GA / GTM / Pixel / affiliate / sponsored / LiveChat | `[SEC:ADS]` |
| `ADS_STORE` | 3 | `AUTO` | APK atau Play Store listing teridentifikasi | `[SEC:ADS]` |
| `PAY_BANK` | 4 | `SEMI` | Rekening bank deposit publik: bank, nomor, nama terpampang tanpa login | `[SEC:PAY]` |
| `PAY_EWALLET` | 4 | `SEMI` | E-wallet deposit publik dan nama terpampang tanpa login | `[SEC:PAY]` |
| `PAY_QRIS` | 4 | `SEMI` | QRIS merchant / NMID terpampang publik | `[SEC:PAY]` |
| `PAY_VA` | 4 | `AUTO` | Prefix Virtual Account (VA) menandakan payment gateway | `[SEC:PAY]` |
| `PAY_MAP` | 4 | `SEMI` | Peta pembayaran lengkap: instrumen, PG, minimum deposit, jam operasional | `[SEC:PAY]` |
| `PAY_DOSSIER` | 4 | `JURI` | Paket pembayaran siap kirim ke payment gateway atau bank | `[SEC:PAY]` |

*(Catatan penting `PAY_*`: Jika halaman `/deposit` mewajibkan login untuk melihat nomor/nama rekening, **jangan** mengklaim `PAY_BANK`/`PAY_EWALLET`.)*

### 5.5 A.5 Tindakan Terverifikasi (Milestone — Diambil 1 Nilai Tertinggi)

| `item_code` | Poin | Kelas | Dasar Klaim & Bukti Wajib | Tag Seksi PDF |
| :--- | :---: | :---: | :--- | :--- |
| `ACT_TICKET` | 3 | `SEMI` | Laporan abuse terkirim ke registrar/hosting/CDN + punya `ref_id` asli | `[SEC:ACTION]` |
| `ACT_ADUAN` | 3 | `SEMI` | Aduan Komdigi / TrustPositif terkirim + punya `ref_id` nomor aduan asli | `[SEC:ACTION]` |
| `ACT_ACK` | 4 | `SEMI` | Abuse desk membalas secara resmi + `ref_id` | `[SEC:ACTION]` |
| `ACT_AD` | 5 | `JURI` | Iklan dicabut, aplikasi dihapus, atau payment gateway suspend | `[SEC:ACTION]` |
| `ACT_NXDOMAIN` | 5 | `AUTO` | Domain menjadi `NXDOMAIN` atau `5xx` permanen setelah tindakan | `[SEC:ACTION]` |
| `ACT_BLOCK` | 5 | `AUTO` | Blokir terverifikasi dari jejaring ISP Indonesia setelah tindakan | `[SEC:ACTION]` |
| `ACT_MULTIRAIL` | 5 | `SEMI` | `>=2` jalur tindakan aktif sekaligus | `[SEC:ACTION]` |
| `ACT_FULL` | 5 | `JURI` | Klaster `>=10` + payment rail + `>=2` takedown + dossier reproducible | `[SEC:ACTION]` |

## 6. SOP Alur Kerja 9 Langkah OSINT Pasif (Universal)

Jalankan 9 langkah berikut secara berurutan untuk setiap `seed_domain` (baik melalui MCP, skrip Python toolkit, maupun CLI standar):

1. **Normalisasi & Validasi Aktif:** Ubah target menjadi `seed_domain` murni (lowercase, tanpa `https://`, tanpa `www.`, tanpa path/port). Pastikan bukan `.go.id`/`.mil.id`/`.gov`/`.ac.id`/`.edu` dan pastikan situs aktif (`HTTP 200` dengan konten hidup, bukan parkir atau blokir ISP).
2. **Subdomain & DNS Pasif:** Kumpulkan subdomain pasif dan resolusi record `A`, `AAAA`, `CNAME`, `MX`, `NS`, `TXT`.
3. **WHOIS & RDAP:** Ambil registrar, tanggal pembuatan/kedaluwarsa, nameserver, ASN, dan alamat email `abuse@...`.
4. **TLS, Fingerprint, Kata Kunci, Pelacak & Redirect:**
   - Ambil sertifikat TLS (`issuer`, `SAN`, `notBefore`, `notAfter`, `cert_sha256`) dan cek `crt.sh`.
   - Hitung **`SHA-256 Body`** dan **`Favicon mmh3`** (32-bit signed MurmurHash3 dari base64 favicon).
   - Ekstrak judul halaman, kata kunci judol, dan **kutipan teks verbatim** (RTP, Deposit/WD, pasaran, minimal transaksi, live chat).
   - Audit pelacak (`GA`, `GTM`, `AdSense`, `Meta Pixel`, parameter `?ref=`/`?clickid=`, `rel="sponsored"`, LiveChat), klaim legal (lisensi, ToS, 18+, Copyright, inkonsistensi), tautan APK/Play Store, serta halaman `/link-alternatif`.
   - **Syarat `ADS_REDIRECT`:** Telusuri rantai redirect iklan/bio (`taplink.asia`, `csnlink.bio`, `heylink.me`, `mez.ink`, `/link-alternatif`) secara *read-only* (**minimal 2 hop nyata, maksimal 5 hop**, contoh: `301/302 -> 200`). Jangan klaim `ADS_REDIRECT` jika hanya 1 URL langsung `200 OK`.
5. **Arsip & Indeks Publik:** Ambil arsip/metadata pasif (`urlscan.io`, Shodan pasif, Google Ad Library) tanpa memicu pemindaian aktif.
6. **Pemeriksaan Halaman Pembayaran Publik (`/deposit`):** Cek halaman deposit tanpa login. Jika nomor/nama rekening, e-wallet, QRIS/NMID, atau prefix VA terpampang publik, dokumentasikan lengkap beserta screenshotnya. Jika terkunci login, catat di `[SEC:PAY]` dan **jangan klaim `PAY_*`**.
7. **Bukti Visual Ber-Timestamp:** Ambil screenshot *full-page* PNG beresolusi penuh dengan banner/bar URL dan jam WIB asli (`URL: https://<final_url> | Captured: YYYY-MM-DDTHH:MM:SS+07:00 | Raw DOM unmodified`) untuk beranda serta halaman pendukung (`/link-alternatif`, `/deposit`, Network/redirect, tiket abuse).
8. **Baseline Efek & Pelaporan Abuse:** Catat **baseline awal** sebelum/saat melapor (Google Safe Browsing, indeks Google `site:domain`, DNS `A`, Play Store). Kirim laporan resmi ke abuse desk registrar/hosting/CDN/Komdigi dan simpan `ref_id` persis + screenshot konfirmasi. Jangan klaim poin 5 (`ACT_NXDOMAIN`/`ACT_BLOCK`/`ACT_AD`) sebelum efeknya benar-benar terjadi — susulkan lewat **Update Bukti 5×**.
9. **Kompilasi Paket & Validasi Pra-Audit:** Susun `manifest.json` (hash SHA-256 bukti mentah), bangun `dossier.pdf` (2-pass agar nomor halaman `evidence_page` 100% sinkron) dan `claims.json`, lalu jalankan validasi deterministik + tinjauan konsistensi via Netra AI.

## 7. Spesifikasi Wajib `dossier.pdf` (Lampiran D & Tag Mesin)

Setiap submission wajib menghasilkan **tepat 1 file `dossier.pdf`**:
- Ukuran maksimal **25 MB**.
- Wajib memiliki **text layer murni** (dirender HTML→PDF lewat Chromium/Edge headless; dilarang PDF hasil scan/gambar tempelan tanpa teks).
- Wajib menggunakan **tag mesin `[SEC:...]`** di kanan atas tiap seksi dan **sinkronisasi 2-pass** agar `evidence_page` di `claims.json` dan Tabel Halaman 1 cocok 100% dengan halaman fisik PDF.
- **Efisiensi konten:** Jangan tempel ribuan baris HTML mentah ke PDF; tampilkan ringkasan kunci dan simpan seluruh file mentah di folder `raw/`.

### Struktur Halaman Standar

1. **Halaman 1 — Sampul, Metadata, Ringkasan & Tabel Klaim:**
   - Header: `HACKATHON 303 | BERANTAS WEB ILEGAL DI INDO | <SUBMISSION_ID> | Tim MEKARA`
   - Tabel Metadata: `Submission ID`, `Tim` (`MEKARA`), `Seed Domain`, `Kategori Klaim`, `Waktu Temuan` (`+07:00`), `Kontak Ketua` (`eralsadewa85@gmail.com`), ID Klaster & jumlah domain.
   - Ringkasan 1 paragraf & **Metode** (wajib menjelaskan metode OSINT pasif + peran konkret `deepseek/deepseek-v4.1-flash:uncensored via api.netra.sh`).
   - Tabel Daftar Klaim Item (`item_code`, `Dasar Klaim`, `Kelas`, `Poin`, `Bukti` → `Hal. X`) + baris **Total Mentah** dan **Skor Efektif Setelah Cap 20**.
   - Kotak **Pernyataan Integritas** (100% pasif tanpa modifikasi DOM, tanpa pemalsuan tiket, tanpa PII korban/kredensial bocor, diverifikasi manual terhadap bukti mentah).
2. **`[SEC:CLAIMS]` — Blok Terstruktur `claims.json`:** Salinan utuh JSON `claims.json` dalam kotak monospace.
3. **`[SEC:ACTIVE]` — Bukti Situs Aktif & Infrastruktur:** URL final & HTTP status, `SHA-256 Body`, DNS `A`/`NS`/`MX`, WHOIS/RDAP (registrar + email `abuse@...`), IP/ASN, permalink `urlscan.io`, **`Favicon mmh3`**, ringkasan *raw HTTP response headers*, dan **Screenshot 01 (Beranda)** ber-banner URL + jam WIB.
4. **`[SEC:JUDOL]` — Elemen Judi Daring Terverifikasi:** Judul halaman, daftar kata kunci judol terdeteksi, **kutipan teks verbatim**, tabel elemen (RTP, Deposit/WD, pasaran, minimal transaksi, live chat).
5. **`[SEC:CLUSTER]` — Klaster Domain & Sinyal Independen:** TLS SAN, `crt.sh`, daftar Link Alternatif/Mirror + **Screenshot 02**, Tabel Domain Anggota (`eTLD+1`) berisi **nilai bukti sinyal konkret per domain** (HTTP status, `Favicon mmh3`, ID GA/GTM/Pixel, APK SHA-256, atau tujuan redirect — bukan teks generik seragam), serta **peringatan metodologis** bahwa NS pair/shared IP bukan bukti tunggal.
6. **`[SEC:PAY]` — Instrumen Pembayaran Publik (Tanpa Login):** Tabel metode deposit (Bank, nomor & nama rekening, E-wallet, QRIS/NMID, prefix VA & PG, minimal deposit) + **Screenshot 03 (`/deposit`)**. *(Jika terkunci login, tulis catatan eksplisit dan kosongkan klaim `PAY_*`.)*
7. **`[SEC:ADS]` — Jaringan Iklan, Pelacak, Redirect & Klaim Legal:** Daftar GA, GTM, AdSense, Meta Pixel, affiliate/sponsored, LiveChat, APK/Play Store, **Rantai Redirect Iklan/Bio nyata (`>=2 hop`, `<=5 hop`)** + **Screenshot 04**, serta Tabel Klaim Legal (lisensi, ToS, badge 18+, Copyright, inkonsistensi).
8. **`[SEC:ACTION]` — Laporan Tindakan, Baseline Efek & Penutup:** Tabel tiket abuse/aduan (`Jalur`, `Tujuan`, `Ref ID`, `Status & waktu kirim`) + **Screenshot 05 (konfirmasi tiket)**, **Tabel Baseline Kondisi Awal saat Submit** (Safe Browsing, `site:domain` Google, DNS A, Play Store), serta **Catatan Penutup** (hal yang tidak diklaim, ketersediaan arsip mentah untuk audit, nama tim & email ketua).

## 8. Spesifikasi & Template Resmi `claims.json` (Lampiran B)

Aturan validasi skema:
- `submission_id`: string unik (format rekomendasi `SUB-000001` atau `MEKARA-<SLUG>-<MMDDHHMM>`).
- `team`: `"MEKARA"`, `contact`: `"eralsadewa85@gmail.com"`.
- `seed_domain`: 1 domain lowercase, tanpa `https://`, tanpa `www.`, tanpa path/port.
- `category_claim`: `"judol"` | `"penipuan"` | `"ilegal_lain"` | `"tidak_yakin"`.
- `found_at`: ISO 8601 WIB (`+07:00`), berusia `<= 24 jam`.
- `cluster_claim`: array `eTLD+1` unik **tanpa mengulang `seed_domain`** (kosongkan `[]` untuk mode Non-Klaster).
- `ai_used`: wajib array `["deepseek/deepseek-v4.1-flash:uncensored via api.netra.sh"]`.
- `ref_id`: wajib diisi persis pada objek klaim `ACT_TICKET`, `ACT_ADUAN`, atau `ACT_ACK`.
- **Jangan menambahkan field asing** di luar skema resmi.

### 8.1 Template Mode Klaster (Tahap 1 — 4 Klaster Utama & Klaster Baru)

```json
{
  "submission_id": "SUB-000001",
  "team": "MEKARA",
  "seed_domain": "contohslot88.site",
  "category_claim": "judol",
  "found_at": "2026-12-06T00:05:00+07:00",
  "claims": [
    { "item_code": "EVID_BASIC", "evidence_page": 3 },
    { "item_code": "EVID_ACTIVE", "evidence_page": 3 },
    { "item_code": "EVID_FINGERPRINT", "evidence_page": 3 },
    { "item_code": "EVID_KEYWORD", "evidence_page": 4 },
    { "item_code": "LINK_ALT", "evidence_page": 5 },
    { "item_code": "KLASTER_SIG2", "evidence_page": 5 },
    { "item_code": "KLASTER_3", "evidence_page": 5 },
    { "item_code": "KLASTER_10", "evidence_page": 5 },
    { "item_code": "KLASTER_DOSSIER", "evidence_page": 5 },
    { "item_code": "ADS_NETWORK", "evidence_page": 7 },
    { "item_code": "ADS_REDIRECT", "evidence_page": 7 },
    { "item_code": "ADS_AUDIT", "evidence_page": 7 },
    { "item_code": "LEGAL_CLAIM", "evidence_page": 7 },
    { "item_code": "ACT_TICKET", "evidence_page": 8, "ref_id": "HS-2291-XYZ" }
  ],
  "cluster_claim": [
    "mirror1.work",
    "mirror2.org",
    "mirror3.online"
  ],
  "tools_used": [
    "subfinder",
    "dnsx",
    "rdap.org",
    "crt.sh",
    "urlscan.io",
    "httpx",
    "playwright-chromium",
    "tls-fingerprint"
  ],
  "ai_used": [
    "deepseek/deepseek-v4.1-flash:uncensored via api.netra.sh"
  ],
  "contact": "eralsadewa85@gmail.com"
}
```

### 8.2 Template Mode Non-Klaster (Uji Submit #5 & Skenario A Kuota #5–#60)

```json
{
  "submission_id": "SUB-000005",
  "team": "MEKARA",
  "seed_domain": "contohsolo.xyz",
  "category_claim": "judol",
  "found_at": "2026-12-06T00:25:00+07:00",
  "claims": [
    { "item_code": "EVID_BASIC", "evidence_page": 3 },
    { "item_code": "EVID_ACTIVE", "evidence_page": 3 },
    { "item_code": "EVID_FINGERPRINT", "evidence_page": 3 },
    { "item_code": "EVID_KEYWORD", "evidence_page": 4 },
    { "item_code": "LINK_ALT", "evidence_page": 5 },
    { "item_code": "ADS_REDIRECT", "evidence_page": 7 },
    { "item_code": "ADS_AUDIT", "evidence_page": 7 },
    { "item_code": "LEGAL_CLAIM", "evidence_page": 7 }
  ],
  "cluster_claim": [],
  "tools_used": [
    "subfinder",
    "dnsx",
    "rdap.org",
    "crt.sh",
    "httpx",
    "playwright-chromium",
    "tls-fingerprint"
  ],
  "ai_used": [
    "deepseek/deepseek-v4.1-flash:uncensored via api.netra.sh"
  ],
  "contact": "eralsadewa85@gmail.com"
}
```

## 9. Panduan Modular Eksekusi per Setup Anggota Tim MEKARA

Dokumen ini dipakai lintas seluruh anggota dan AI agent. Pilih modul eksekusi sesuai mesin yang sedang digunakan:

### 9.1 Setup Eral — MCP `osint-passive` & LiteLLM Proxy
- **Rate Limiter:** Jaga panggilan Netra di **≤25 RPM** melalui LiteLLM Proxy.
- **Alur Tool MCP:** Jalankan berurutan `passive_subfinder` → `passive_dnsx` → `passive_rdap_whois` → `passive_tls_and_fingerprint` → `passive_urlscan_search` / `passive_shodan_lookup` → `light_httpx_probe` → `capture_playwright_evidence` → `build_evidence_manifest` → `compile_submission_package`.
- **Mode Klaster vs Non-Klaster:** Gunakan flag `include_cluster=True` untuk 4 klaster utama (dan klaster lanjutan jika Skenario B), atau `include_cluster=False` dengan `"cluster_claim": []` untuk uji submit #5 dan Skenario A.

### 9.2 Setup Naufal — Toolkit Windows PowerShell 5.1 (`D:\Lomba\IMPHNEN\`)
- **Aturan Lingkungan Windows:** Gunakan PowerShell 5.1 dengan pemisah `;` dan cek `$LASTEXITCODE` (**jangan** gunakan `&&`). Jalankan proses browser/build **berurutan 1 per 1** agar laptop tidak lag.
- **Keamanan Git & Kunci:** `NETRA_API_KEY` disimpan di `D:\Lomba\IMPHNEN\toolkit\.env`. Repo bersifat **Private** dan `.gitignore` memblokir `.env`, `cases/`, `logs/`, `targets.csv`, `*.pdf`, `*.png`. **Dilarang** memakai `git add -f` pada file tersebut.
- **Skrip Siap Pakai (`D:\Lomba\IMPHNEN\toolkit\`):**
  - `osint_recon.py`: OSINT pasif + screenshot ber-timestamp + guard `.go.id`/`.mil.id` + guard blokir/parkir + Netra (`--with-ai`).
  - `dossier_builder.py`: Generator 2-pass `dossier.pdf` (text layer + screenshot di `[SEC:ACTIVE]`) & `claims.json`.
  - `validate_submission.py`: Validator deterministik Lampiran C + audit konsistensi Netra (`--ask-ai`).
  - `build_submissions.py`: Runner berurutan 1-per-1 untuk target unik `build/links.json` (dedup klaster otomatis).
  - `screen_links.py`, `netra_client.py` (limiter 25 RPM, retry 429, log `logs/netra_usage.jsonl`), `constants.py`.
- **Inventaris Aset Data Pra-Lomba (Wajib Refresh Mulai `00.01 WIB` 6 Des 2026):**
  - **5 Klaster Prioritas Utama (`19–20/20`):**
    1. `SUB-000001` — `igamble247game.cc` (`25 mentah -> 20/20`, 10 domain) → `cases\igamble247\igamble247_latihan_lengkap` *(Catatan: `/deposit` butuh login — jangan klaim `PAY_BANK`!)*
    2. `SUB-000002` — `kofitoto88mm.site` (`22 mentah -> 20/20`, 12 domain) → `cases\kofitoto88mm\kofitoto88mm.site_20261205_164842`
    3. `SUB-000003` — `kingjr99indo.online` (`20 mentah -> 20/20`, 4 domain) → `cases\kingjr99indo\kingjr99indo.online_20261205_161030`
    4. `SUB-000004` — `lc014.terbit128.live` (`19 mentah -> 19/20`, 3 domain) → `cases\terbit128\terbit128_latihan_lengkap`
    5. `SUB-000013` — `citibet88sui.site` (`19 mentah -> 19/20`, 8 domain) → `cases\citibet88sui\citibet88sui.site_20261205_202734` *(cadangan utama / tukar slot #4)*
  - **7 Klaster Cadangan Siap (`3–13/20`):** `SUB-000005` `airbet88pastijackpot11.xyz` (`13/20`), `SUB-000006` `a.acep777.com` (`11/20`), `SUB-000007` `nagatoto88.baby` (`11/20`), `SUB-000008` `salsa18nice.com` (`9/20`), `SUB-000009` `gading389.space` (`8/20`), `SUB-000010` `t6g7.rosereports.com` (`8/20` — *wajib cek ulang screenshot hari-H karena ukuran awal kecil ~9,7 KB*), `SUB-000011` `eraplay88gg.com` (`3/20`).
  - **Bank Target Baru (`D:\Lomba\IMPHNEN\build\`):**
    - `build\links.json`, `build\hasil_links_triage.csv`, `build\cluster_map.json`: **60 kandidat klaster unik** (`54` belum digenerate PDF).
    - `build\hasil_filter_judol_indo.csv`: **924 domain judol Indonesia aktif (`HTTP 200`) terdeduplikasi ketat** (`28` dari `opung anjink.txt`, `233` dari `my_fresh_targets.txt`, `663` dari `backup_platform_targets.txt` `*.pages.dev`). Prioritaskan baris teratas domain mandiri ber-tracker & APK (`stasiunplay.live`, `mainb88.xyz`, `88visa.space`, `dadu4dtogel.com`, `mabcafe.com`, `slotunited-id.xyz`, `ketuaslotnusantara.com`, `menujusukses.vip`, `huypizzaspeed.com`, `login.aauw-il.org`).
    - `build\report\duplikat_klaster_dihapus.csv` (`131` domain) & `build\report\arsip_duplikat_cases\`: **JANGAN** dijadikan klaster terpisah — gunakan hanya untuk memperkaya daftar mirror pendamping (mis. `mainbolaasia.cam` + `sgpbola88.org` untuk klaster `mainb88.xyz` BOLA88; `visa150mu.in` + `visa88zeus.net` untuk `88visa.space` VISABET88).
- **Perintah Eksekusi Hari-H (`00.01 WIB`):**
  1. Refresh 5 klaster utama dengan `osint_recon.py --with-ai`, rebuild dengan `dossier_builder.py` (memakai `override.json` masing-masing, `--team "MEKARA" --contact "eralsadewa85@gmail.com"`), lalu validasi dengan `validate_submission.py --ask-ai`.
  2. Proses batch target lanjutan secara berurutan 1-per-1:
     ```powershell
     python -u D:\Lomba\IMPHNEN\toolkit\build_submissions.py --limit 10 --with-ai --ask-ai --team "MEKARA" --contact "eralsadewa85@gmail.com"
     ```

### 9.3 Setup Awal — CLI Agnostik, Struktur Folder Output & Antrean `submission-mapper`
- **Struktur Folder Wajib per `seed_domain`:**
  ```text
  <nama-folder-target>/
  ├── claims.json          # Wajib, skema resmi Lampiran B
  ├── dossier.pdf          # Wajib, maks. 25 MB, ber-text layer
  ├── screenshots/         # Cadangan PNG resolusi penuh untuk audit
  │   ├── 01_home.png
  │   ├── 02_link_alt.png
  │   ├── 03_deposit.png
  │   ├── 04_redirect.png
  │   └── 05_ticket.png
  └── raw/                 # Bukti mentah (curl, dig, whois, html, manifest/log)
      ├── headers.txt
      ├── dns_whois.txt
      └── notes_tools.txt
  ```
- **Alur Antrean Cooldown (`submission-mapper`, `http://localhost:3002`):**
  1. Unggah setiap folder yang sudah lolos Checklist Bagian 10 ke `submission-mapper`.
  2. Aplikasi memverifikasi keberadaan `claims.json`, `dossier.pdf` (≤25 MB), membaca `seed_domain`, dan menyusun jadwal submit per jeda 5 menit.
  3. Susun **4 klaster terkuat** di slot `#1`–`#4`, dan **1 uji Non-Klaster** di slot `#5` untuk kalibrasi backend.
  4. Saat slot tiba, download paket → unggah ke dashboard `imphnen` → klik **✓ Sudah Submit** agar timer cooldown 5 menit berjalan otomatis.

## 10. Checklist Audit Mandiri Pra-Submit (Wajib Lolos 100%)

Sebelum AI menyerahkan folder submission kepada operator untuk diunggah ke `submission-mapper` dan dashboard `imphnen`, seluruh item berikut wajib berstatus **LULUS**:

- [ ] `seed_domain` huruf kecil, tanpa `https://`, tanpa `www.`, tanpa path/port, bukan `.go.id`/`.mil.id`/`.gov`/`.ac.id`/`.edu`, dan belum pernah disubmit tim MEKARA sebelumnya.
- [ ] Situs terbukti **aktif (`HTTP 200`)** saat diperiksa (bukan mati, parkir, atau blokir ISP).
- [ ] `team == "MEKARA"`, `contact == "eralsadewa85@gmail.com"`, dan tidak ada teks placeholder (`"Tim Latihan"`, `"Garuda Null"`, `"ketua@example.com"`).
- [ ] `found_at` berformat ISO 8601 `+07:00` dan berusia **`<= 24 jam`** pada hari lomba (6 Desember 2026).
- [ ] `ai_used` berbentuk array `["deepseek/deepseek-v4.1-flash:uncensored via api.netra.sh"]`, trafik API Netra benar-benar tereksekusi (`logs/netra_usage.jsonl` bertambah), dan peran AI dijelaskan di bagian Metode `dossier.pdf`.
- [ ] Seluruh `item_code` memakai kode resmi Lampiran A, **nol klaim `DEEP_*`**, dan tidak ada field asing di `claims.json`.
- [ ] Setiap `item_code` di `claims.json` dan Tabel Hal. 1 **cocok 100%** dengan nomor halaman `evidence_page` dan bukti nyata pada `[SEC:...]` di `dossier.pdf`.
- [ ] Syarat berjenjang terpenuhi: ada minimal 1 `AUTO` valid (jika ada klaim `JURI`), minimal 1 item poin `1–4` valid (jika ada poin `5`), dan hanya 1 nilai tertinggi untuk `ACT_*`.
- [ ] Untuk klaim `KLASTER_*`: dibentuk dari **`>=2` kelas sinyal independen** (bukan hanya NS pair/shared IP), subdomain sudah di-dedup ke `eTLD+1`, `cluster_claim` tidak mengulang `seed_domain`, dan tabel `[SEC:CLUSTER]` memuat bukti konkret per domain.
- [ ] Untuk klaim `ADS_REDIRECT`: `[SEC:ADS]` memuat rantai redirect nyata (`>=2 hop`, `<=5 hop`), bukan 1 URL langsung `200 OK`.
- [ ] Untuk klaim `PAY_*`: instrumen pembayaran terbukti terpampang publik tanpa login.
- [ ] Untuk klaim `ACT_TICKET`/`ACT_ADUAN`/`ACT_ACK`: `ref_id` asli tertulis persis sesuai bukti tiket, dan baseline kondisi awal tercatat di `[SEC:ACTION]`.
- [ ] Tidak ada NIK, nomor HP korban, atau kredensial pengguna bocor di dossier.
- [ ] Semua screenshot menampilkan bar URL dan jam WIB asli tanpa modifikasi DOM, tidak duplikat lintas domain.
- [ ] File `dossier.pdf` berukuran **`<= 25 MB`** dan memiliki **text layer murni** (0 halaman gambar tanpa teks).
- [ ] Seluruh tools, versi, dan arsip mentah (`raw/` & `screenshots/`) tersimpan rapi untuk audit (`2×24 jam`) dan *write-up* Top 20 (`3×24 jam`).
