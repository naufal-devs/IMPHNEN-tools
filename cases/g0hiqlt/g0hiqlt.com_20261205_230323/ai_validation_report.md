# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T09:57:05+07:00 WIB

# Pra-Audit Review — SUB-000035 (MEKARA)

Berikut pemeriksaan per item_code terhadap bukti di dossier. Saya tidak memberi skor final; ini hanya catatan kesesuaian bukti dan risiko.

## Ringkasan cepat
- **Bukti kuat & sesuai:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, KLASTER_SIG2, KLASTER_3, KLASTER_10, LEGAL_CLAIM.
- **Perlu perhatian / klaim lemah:** ADS_REDIRECT, ADS_AUDIT, LEGAL_INCONSISTENT.
- **Potensi pelanggaran aturan:** tidak ada NIK/HP mentah — aman. Namun ada **inkonsistensi internal** (lihat bawah) yang bisa memicu pertanyaan auditor.

---

## Per item_code

**EVID_BASIC (hal. 5) — OK**
Ada URL final, HTTP 200, SHA-256 body, screenshot ber-timestamp, header respons. Memadai.

**EVID_ACTIVE (hal. 5) — OK**
Header (CF-Ray, X-Data-Time, X-Version), IP/ASN (Cloudflare 104.18.x), registrar Gname, favicon mmh3. Memadai. Catatan kecil: "permalink arsip" disebut di tabel klaim tapi tidak terlihat eksplisit di kutipan — pastikan ada di hal. 5 penuh.

**EVID_KEYWORD (hal. 6) — OK**
Kutipan verbatim memuat slot, casino, deposit, penarikan, bonus, RTP/provider, 18+. Kuat.

**EVID_FINGERPRINT (hal. 5) — OK**
tenantId 5232594, FLogo.png, favicon mmh3 721516314, hosting Cloudflare/R2, registrar. Memadai.

**LINK_ALT (hal. 7) — OK**
Daftar mirror ≥2 terpenuhi (banyak). Kuat.

**KLASTER_SIG2 / KLASTER_3 / KLASTER_10 (hal. 7) — OK secara struktur, tapi ada isu sinyal**
- Jumlah domain ≥10 terpenuhi (15 domain).
- **Isu penting:** "Kelas Sinyal Independen" yang diklaim untuk *setiap* domain isinya **sama persis** (tenantId + favicon + rantai rotator). Ini sebenarnya **satu keluarga sinyal konfigurasi**, bukan benar-benar "≥2 kelas independen" dalam arti berbeda jenis (mis. DNS/registrar/TLS/ASN vs konten). Untuk KLASTER_SIG2/KLASTER_3, sebaiknya tegaskan kelas yang benar-benar berbeda (mis. konfigurasi tenant vs favicon hash vs redirect chain vs TLS SAN). Kalau auditor ketat, "3 sinyal" yang semuanya turunan config yang sama bisa dianggap **klaster sinyal tunggal**.
- **TLS SAN & crt.sh kosong** di kutipan ("TLS SAN: g0hiqlt.com" lalu "crt.sh:" tanpa isi). Ini melemahkan klaim sinyal independen berbasis sertifikat. Perlu dilengkapi atau dihapus dari dasar klaim.

**ADS_REDIRECT (hal. 10) — LEMAH**
Klaim: "Rantai redirect iklan ke mirror terdokumentasi (≤5 hop)". Yang ada hanya redirect **antar-domain milik sendiri** (8hhh5/6 → seed). Tidak ada bukti ini **redirect iklan** (mis. dari iklan/rotator eksternal). Hop-nya memang ≤5, tapi kata "iklan" tidak terbukti dari kutipan. Risiko: dianggap salah kategori bukti.

**ADS_AUDIT (hal. 10) — LEMAH / berpotensi gugur**
Klaim: "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored". Faktanya dossier menulis: **"GA4/UA, GTM, Meta Pixel, dan AdSense tidak ditemukan pada DOM SPA."** Jadi "lengkap" di sini artinya *audit menyatakan tidak ada*, bukan *ada pelacak*. Tergantung rubrik: kalau item ini menuntut keberadaan pelacak, klaim ini **tidak terpenuhi**. Yang terbukti hanya "identitas konfigurasi eksklusif window.__APP_CONFIG__". Perlu klarifikasi apakah audit-negatif dihitung.

**LEGAL_CLAIM (hal. 10) — OK**
Lisensi Curaçao, nomor reg, alamat, badge 18+, kontak — terdokumentasi verbatim. Memadai.

**LEGAL_INCONSISTENT (hal. 10) — LEMAH (semi)**
Klaim: "Inkonsistensi terbukti (lisensi palsu, entitas/alamat fiktif)". Bukti yang ada hanya: klaim lisensi Curaçao **bertentangan dengan** frasa "hiburan / permainan sosial". Itu **inkonsistensi naratif**, bukan bukti lisensi palsu/entitas fiktif. Tidak ada verifikasi ke registry Curaçao (mis. cek GLH-OCCHKTW0666862023 ke Gaming Services Provider). Untuk item SEMI 3 poin, ini bisa dianggap **klaim lemah** — sebaiknya turunkan bahasanya jadi "klaim saling bertentangan" atau tambahkan verifikasi lisensi.

---

## Isu lintas-dokumen (penting)
1. **Inkonsistensi jumlah klaster:** Ringkasan menyebut "klaster eksklusif **16 domain**", tetapi `cluster_claim` berisi **15 domain** dan tabel klaster juga 15 (seed + 14). Angka 16 tidak konsisten. Perlu diselaraskan — auditor akan menandai ini.
2. **Screenshot bukti judol** memakai URL `f18nn50.com` (landing pool), bukan seed — sah, tapi pastikan labelnya jelas agar tidak disalahartikan sebagai seed.
3. **Bagian PAY kosong** ("Belum ada data instrumen pembayaran"). Tidak ada item_code pembayaran yang diklaim, jadi tidak fatal — tapi melemahkan narasi "Deposit/Penarikan" yang disebut di ringkasan. Bila ada item pembayaran di rubrik, ini celah.
4. **Bagian ACTION kosong** (belum ada tiket abuse). Tidak ada item_code yang bergantung, jadi aman, tapi baseline hanya "DNS aktif, HTTP 200".
5. **Data pribadi:** Pernyataan integritas menyebut tidak ada NIK/HP — dan memang tidak terlihat di kutipan. **Aman**, tidak ada pelanggaran.

---

## Rekomendasi prioritas untuk peserta
1. **Perbaiki/klarifikasi ADS_AUDIT** — jelaskan bahwa ini audit-negatif (tidak ada GA/GTM/Pixel) atau lampirkan
