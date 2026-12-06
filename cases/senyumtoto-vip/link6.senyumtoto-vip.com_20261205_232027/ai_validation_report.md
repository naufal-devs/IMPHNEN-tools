# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T07:38:57+07:00 WIB

# Review Pra-Audit — SUB-000054 (Tim MEKARA)

## Ringkasan Eksekutif
Secara umum dossier ini **kuat dan konsisten**: setiap `item_code` yang diklaim punya jangkar bukti yang bisa ditelusuri di halaman yang dirujuk. Namun ada **beberapa catatan penting** yang perlu peserta cek sebelum audit final — terutama soal **klaim klaster yang bergantung pada sinyal berulang (bukan independen)**, **klaim legal yang tipis**, dan **satu potensi mismatch halaman bukti**.

---

## Pemeriksaan Per Item (claims.json vs dossier)

| item_code | Hal. | Bukti di dossier | Status |
|---|---|---|---|
| EVID_BASIC | 4 | HTTP 200, SHA-256 body, screenshot ber-timestamp, ringkasan | ✅ Memadai |
| EVID_ACTIVE | 4 | Header respons, IP/ASN, NS, registrar, permalink arsip | ✅ Memadai |
| EVID_KEYWORD | 5 | Judul, daftar kata kunci, kutipan verbatim, screenshot RTP | ✅ Memadai |
| EVID_FINGERPRINT | 4 | Favicon mmh3, NS Cloudflare, registrar, CSP | ✅ Memadai |
| LINK_ALT | 6 | Daftar mirror ≥2 (jauh lebih dari 2) | ✅ Memadai |
| KLASTER_SIG2 | 6 | Lihat catatan klaster di bawah | ⚠️ Perlu diperjelas |
| KLASTER_3 | 6 | Lihat catatan klaster | ⚠️ Perlu diperjelas |
| KLASTER_10 | 6 | 10 domain anggota + seed = 11 eTLD+1 | ⚠️ Perlu diperjelas |
| ADS_REDIRECT | 9 | Rantai 4-hop terdokumentasi (≤5 hop) | ✅ Memadai |
| ADS_AUDIT | 9 | Stape GTM, CSP memuat GA/GTM/DoubleClick | ✅ Memadai |
| ADS_STORE | 9 | senyumtoto.apk HTTP 200 + ukuran byte | ✅ Memadai |
| LEGAL_CLAIM | 9 | Badge 18+, "tanpa badan hukum resmi" | ⚠️ Tipis |
| LEGAL_INCONSISTENT | 9 | Lihat catatan legal | ⚠️ Perlu bukti eksplisit |

---

## Catatan Kritis

### 1. 🔴 Klaster: sinyal "independen" sebagian besar berulang
Tabel klaster mengulang **string sinyal yang sama persis** untuk setiap domain:
`rel_canonical…, ns_cloudflare_kembar…, shortlink_kampanye…, shared_asset_host…`

Ini berisiko dibaca auditor sebagai **satu kelas sinyal yang di-klaim empat kali**, bukan empat kelas independen. Yang benar-benar berbeda per domain hanya **nilai bukti konkret**-nya. Untuk `KLASTER_SIG2` (butuh ≥2 kelas independen) dan `KLASTER_3` (≥2 kelas per domain), sebaiknya peserta:
- Menandai kelas mana yang benar-benar **terbukti pada domain itu** (mis. NS kembar hanya valid untuk pasangan yang benar-benar berbagi NS — `senyumtoto-vip.com`+`senyumtotod2.com` untuk alberto/nelly; `senyumtotonih.com`+`prediksi-senyumtoto.xyz` untuk kate/mark).
- **Jangan** menempelkan sinyal NS kembar ke domain yang tidak berbagi NS (mis. `senyumtotokl4.com`, `senyumtotov5.com` hanya disebut sebagai hop redirect — NS-nya tidak diverifikasi).

### 2. 🟠 KLASTER_10 — verifikasi per domain belum merata
Dari 10 domain anggota, beberapa hanya dibuktikan lewat **peran dalam rantai redirect** (`senyumtotokl4.com`, `senyumtotov5.com`) tanpa status HTTP/NS mandiri. Untuk klaim ≥10 domain "terverifikasi", idealnya tiap domain punya minimal status respons + satu sinyal identitas. Saat ini `carisituskami.com` juga muncul di daftar mirror tapi **tidak punya baris di tabel klaster** — perlu dilengkapi atau dijelaskan.

### 3. 🟠 LEGAL_INCONSISTENT (SEMI) — bukti inkonsistensi belum eksplisit
Dossier menyebut "badge 18+ tanpa badan hukum resmi", tapi **tidak mengutip** elemen legal apa pun (footer, klaim lisensi, nama entitas, alamat). Untuk klaim inkonsistensi, auditor butuh:
- Kutipan verbatim klaim legal (mis. "berlisensi…", nama PT/entitas).
- Bukti pembanding bahwa klaim itu palsu/tak berdasar (mis. tidak ada di daftar lisensi, alamat fiktif).
Tanpa itu, `LEGAL_CLAIM` dan `LEGAL_INCONSISTENT` sama-sama lemah.

### 4. 🟡 Potensi mismatch halaman bukti
- `EVID_KEYWORD` (Hal. 5) menyertakan screenshot dari **`rtp4.prediksi-senyumtoto.xyz`**, bukan dari seed. Kata kunci memang terverifikasi di seed, tapi screenshot-nya dari domain lain — pastikan tidak membingungkan auditor.
- `ADS_REDIRECT`/`ADS_AUDIT`/`ADS_STORE`/`LEGAL_*` semuanya menunjuk **Hal. 9**, padahal narasi redirect & APK muncul di Ringkasan (Hal. 1) dan klaster (Hal. 6). Pastikan Hal. 9 memang memuat bukti mentah (header redirect, listing APK, kutipan legal), bukan sekadar rujukan silang.

### 5. 🟢 Privasi (NIK/HP)
Pernyataan integritas sudah menyebut tidak ada NIK/HP. **Tidak ditemukan** NIK/HP mentah di dossier — hanya email ketua (`eralsadewa85@gmail.com`) yang memang wajar. ✅ Tidak ada pelanggaran.

### 6. 🟡 Catatan kecil lain
- `tools_used` memuat `"none"` — sebaiknya dihapus atau dijelaskan.
- `crt.sh:` di bagian TLS SAN **kosong** (tidak ada output) — lengkapi atau hapus agar tidak terkesan klaim tanpa isi.
- Tanggal `found_at` 2026-12-05 konsisten dengan header `Date` — ✅.

---

## Rekomendasi Tindakan (untuk peserta)
1. **Perbaiki tabel klaster**: tandai sinyal yang benar-benar terverifikasi per domain; jangan seragamkan.
2. **Lengkapi bukti per
