# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T01:40:41+07:00 WIB

# Pra-Audit Review — SUB-000023 (Tim MEKARA)

Berikut pemeriksaan per item_code terhadap dossier. Saya **tidak** menetapkan skor; ini hanya catatan kesesuaian bukti.

## Ringkasan Kesesuaian Bukti

| item_code | Hal. | Status Bukti | Catatan |
|---|---|---|---|
| EVID_BASIC | 3 | ✅ Kuat | HTTP 200, SHA-256 body, screenshot ber-timestamp, registrar GoDaddy, NS Cloudflare. |
| EVID_ACTIVE | 3 | ✅ Kuat | Header respons mentah (CF-RAY, alt-svc), IP/ASN, permalink arsip. |
| EVID_KEYWORD | 4 | ✅ Kuat | Daftar kata kunci judol eksplisit + kutipan verbatim judul & RTP/deposit. |
| EVID_FINGERPRINT | 3 | ⚠️ Lemah | Lihat catatan #1 — field `Favicon mmh3` kosong. |
| LINK_ALT | 5 | ✅ Kuat | ≥2 mirror (arunika.me/sarang777, dewiku88.pw, dll). |
| KLASTER_SIG2 | 5 | ⚠️ Perlu perhatian | Lihat catatan #2 — sinyal "independen" sebagian bukan kelas berbeda. |
| KLASTER_3 | 5 | ⚠️ Perlu perhatian | Lihat catatan #2 & #3. |
| ADS_REDIRECT | 8 | ✅ Kuat | Rantai 301 terdokumentasi (stussyclothing→seed; ctminority→nelsonsoncampus), ≤5 hop. |
| ADS_AUDIT | 8 | ⚠️ Sebagian | Lihat catatan #4 — AdSense kosong, GTM kosong. |
| LEGAL_CLAIM | 8 | ⚠️ Lemah | Lihat catatan #5 — klaim legal generik, bukan lisensi/ToS/badge 18+ eksplisit. |

## Catatan Detail

**1. EVID_FINGERPRINT (Hal. 3) — bukti tidak lengkap.**
Baris `Favicon mmh3` tidak memiliki nilai (kosong). Fingerprint framework/tema WordPress hanya tersirat dari `/wp-content/` di ringkasan, bukan ditampilkan eksplisit di blok bukti. Disarankan menambahkan hash favicon dan bukti generator/tema.

**2. KLASTER_SIG2 / KLASTER_3 — risiko "sinyal klaster tunggal".**
Keempat "kelas sinyal independen" yang dicantumkan untuk **setiap** domain anggota sebenarnya adalah **satu set sinyal identik yang di-copy-paste** ke semua baris:
- `tracker_ga_G_V3RHCPZTVJ`
- `pixel_fb_..._dan_twitter_...`
- `http_301_redirect_stussyclothing_ctminoritybusiness`
- `wordpress_amp_seo_cloaking_sarang777`

Ini bukan empat kelas independen per domain — melainkan **satu keluarga sinyal pelacak (GA+Pixel)** yang diulang. Untuk memenuhi "≥2 kelas independen" secara defensible, sebaiknya pisahkan kelas secara nyata, misalnya: (a) sinyal pelacak, (b) sinyal redirect 301, (c) sinyal konten judol (judul SARANG777/DEWIKU88/dll). Saat ini kelas (b) dan (c) tercampur dalam satu label. **Rekomendasi: rapikan tabel agar kelas sinyal benar-benar berbeda per domain.**

**3. KLASTER_3 — dedup & keanggotaan.**
- `stussyclothing.es` dan `ctminoritybusiness.com` adalah **sumber redirect**, bukan tujuan judol — keduanya redirect ke seed/nelsonsoncampus. Perlu ditegaskan apakah keduanya dihitung sebagai "domain anggota klaster" atau hanya "pembawa sinyal". Jika dihitung, pastikan ≥3 domain **tujuan** yang benar-benar judol (dewiku88, nelsonsoncampus, shopcopper, lp-anakraja777) terpisah dari sumber redirect.
- `arunika.me/sarang777` muncul sebagai CTA/mirror tapi **tidak** masuk `cluster_claim` — konsisten atau tidak perlu diklarifikasi.

**4. ADS_AUDIT (Hal. 8) — audit pelacak tidak lengkap.**
`AdSense:` dan `GTM:` kosong. Klaim "audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored" tidak sepenuhnya didukung karena GTM dan AdSense tidak terisi. Yang ada: GA, Meta Pixel, Twitter Pixel, Criteo, affiliate arunika. **Turunkan klaim atau lengkapi bukti GTM/AdSense.**

**5. LEGAL_CLAIM (Hal. 8) — klaim lemah.**
Teks yang dikutip ("platform hiburan digital serba ada... integrasi sistem proteksi data terenkripsi...") adalah **copy marketing**, bukan bukti lisensi, ToS, badge 18+, atau kontak resmi. Item ini mensyaratkan "lisensi, ToS, badge 18+, kontak resmi didokumentasikan". **Tidak ada badge 18+, tidak ada link ToS, tidak ada kontak resmi yang ditunjukkan.** Risiko klaim ini ditolak auditor. Disarankan menambahkan screenshot footer berisi badge 18+/ToS/kontak, atau turunkan ekspektasi.

## Potensi Pelanggaran Aturan

- **Data pribadi (NIK/HP):** ✅ **Aman.** Tidak ada NIK/HP korban. Kontak ketua (`eralsadewa85@gmail.com`) adalah email publik tim, bukan data korban. Bagian PAY menegaskan tidak ada nomor rekening/nama pemilik ditampilkan. **Tidak ada pelanggaran.**
- **Modifikasi DOM:** Dinyatakan screenshot tanpa edit DOM — konsisten dengan metode pasif yang dideskripsikan. ✅
- **Integritas timestamp:** `found_at` 2026-12-06T01:38:45+07:00 konsisten dengan header `Date: Sat, 05 Dec 2026 15:57:46 GMT` (= 22:57 WIB) — **ada selisih ~2,7 jam** antara header respons dan waktu klaim temuan. Bukan pelanggaran, tapi jika auditor ketat, jelaskan bahwa header adalah waktu request awal dan screenshot diambil belakangan.

## Kesimpulan Pra-Audit (bukan skor final)

- **Kuat & siap:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, LINK_ALT, ADS_REDIRECT.
- **Perlu diperbaiki sebelum submit:** EVID_FINGERPRINT (favicon kosong), KLASTER_SIG2/KLASTER_3 (kelas sin
