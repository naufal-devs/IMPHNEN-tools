# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T00:32:03+07:00 WIB

# Pra-Audit Review — SUB-000004 (MEKARA)

## Ringkasan
Secara umum dossier **cukup kuat dan konsisten** untuk kategori judol. Namun ada **beberapa klaim yang buktinya tipis atau tidak eksplisit** di teks dossier, serta **satu potensi masalah konsistensi** antara `cluster_claim` dan narasi. Berikut rincian per item.

---

## Pemeriksaan per item_code

| item_code | Bukti di dossier? | Catatan |
|---|---|---|
| **EVID_BASIC** | ✅ Hal. 5 | HTTP 200, SHA-256, screenshot ber-timestamp, DNS A. Memadai. |
| **EVID_ACTIVE** | ✅ Hal. 5 | Header lengkap (Server, x-powered-by, CF-RAY), IP, ASN tidak eksplisit disebut tapi IP Cloudflare ada. **ASN tidak tertulis eksplisit** — hanya IP. Sebaiknya cantumkan ASN (Cloudflare AS13335) agar klaim "ASN" di tabel klaim terpenuhi. |
| **EVID_KEYWORD** | ✅ Hal. 6 | Kata kunci (dana, deposit, pragmatic, rtp, slot, togel) + kutipan verbatim + RTP/deposit/WD. Kuat. |
| **EVID_FINGERPRINT** | ⚠️ Hal. 5 | Framework (Express/Angular), CDN (asset01.source-static.us), registrar (NameCheap) ada. **Tema/vendor "rajaplay"** hanya muncul di Ringkasan & Hal. 7 (aset `/assets/rajaplay/terbit128/`), **tidak di Hal. 5**. Rujukan halaman 5 untuk fingerprint vendor kurang pas — pindahkan rujukan atau tambahkan bukti vendor di Hal. 5. |
| **LINK_ALT** | ✅ Hal. 7 | ≥2 mirror (lc017, rtp, app, web-app.terbit128site.app). Memadai. |
| **KLASTER_SIG2** | ✅ Hal. 7 | ≥2 kelas sinyal independen (content_tracker_config + link_alternatif_dan_apk) per domain. Memadai. |
| **KLASTER_3** | ⚠️ Hal. 7 | 3 eTLD+1 ada (terbit128.live, terbit128.xyz, terbit128site.app). **Tapi lihat catatan konsistensi di bawah** — `cluster_claim` di JSON hanya memuat 2 domain, bukan 3. |
| **ADS_AUDIT** | ⚠️ Hal. 9 | GA (G-4J67Q8JM32) & GTM (GTM-N887RCZ3) ada. **AdSense dan Meta Pixel KOSONG** ("AdSense: | Pixel:"). Klaim "GA/GTM/Pixel/affiliate/sponsored" — Pixel & affiliate/sponsored **tidak terbukti**. Ini klaim lemah: turunkan ekspektasi atau tandai "tidak ditemukan". |
| **ADS_STORE** | ✅ Hal. 9 | APK URL eksplisit (TERBIT128_11.0.0.apk). Memadai. (Play Store tidak ada, tapi klaim "APK **atau** Play Store" terpenuhi.) |
| **LEGAL_CLAIM** | ⚠️ Hal. 9 | Ada "Lisensi Tangung Jawab; ©2026 TERBIT128. Copyrights 18+". **ToS dan kontak resmi tidak eksplisit** di teks. Badge 18+ ada. Klaim "ToS, kontak resmi" lemah — verifikasi apakah benar ada di halaman, atau turunkan cakupan klaim. |

---

## ⚠️ Temuan Penting (perlu perhatian peserta)

### 1. Inkonsistensi `cluster_claim` vs narasi KLASTER_3
- `cluster_claim` di JSON: **hanya 2 domain** (`terbit128.xyz`, `web-app.terbit128site.app`).
- Narasi Hal. 7 & Ringkasan: klaim **3 eTLD+1** (termasuk `terbit128.live` sebagai seed).
- **Risiko:** auditor bisa membaca `cluster_claim` sebagai klaim klaster 2 domain, sementara KLASTER_3 butuh ≥3. Seed (`lc014.terbit128.live`) memang bagian klaster, tapi **tidak tercantum di `cluster_claim`**. **Saran:** tambahkan `terbit128.live` (atau seed) ke `cluster_claim` agar konsisten dengan KLASTER_3, atau jelaskan bahwa seed dihitung terpisah.

### 2. Sinyal klaster tunggal / lemah
- Untuk `web-app.terbit128site.app`, sinyal yang disebut: "aset identik /assets/rajaplay/terbit128/ & branding TB28". Ini **satu kelas sinyal (content/branding)** yang dipecah jadi dua frasa. Pastikan benar-benar **≥2 kelas independen** (mis. content_tracker_config + link_alternatif_dan_apk) — dossier menyebut keduanya di kolom "Kelas Sinyal", tapi bukti konkret untuk `link_alternatif_dan_apk` di domain ini **tidak dirinci**. **Perkuat** dengan bukti eksplisit (mis. link balik ke lc014/lc017 atau APK yang sama).

### 3. ADS_AUDIT — klaim berlebih
- Tabel klaim menyebut "GA/GTM/Pixel/affiliate/sponsored", tapi **Pixel kosong, affiliate/sponsored tidak disebut sama sekali** di dossier. Ini **klaim lemah**. Rekomendasi: sesuaikan dasar klaim menjadi "GA/GTM terdeteksi; Pixel/affiliate tidak ditemukan" agar tidak dianggap overclaim.

### 4. EVID_ACTIVE — ASN tidak eksplisit
- Tabel klaim menyebut "header, IP, **ASN**, permalink arsip". Di teks: IP ada, **ASN tidak tertulis**, dan **permalink arsip tidak terlihat** (hanya screenshot ber-timestamp, bukan link arsip seperti Wayback). **Verifikasi** apakah ada permalink arsip; jika tidak, turunkan klaim.

### 5. LEGAL_CLAIM — ToS/kontak resmi tidak terbukti
- Hanya "Lisensi Tangung Jawab; ©2026; 18+" yang eksplisit. **ToS dan kontak resmi** tidak tampak di kutipan. Pastikan ada di halaman, atau sesuaikan.

---

## ✅ Kepatuhan Aturan (Privacy)
- Pernyataan integritas menyebut **tidak ada NIK/HP/kredensial korban** — dan memang **tidak ada data pribadi mentah** di seluruh teks dossier. **Aman.** Kontak yang muncul (`eralsadewa85@gmail.com`, `
