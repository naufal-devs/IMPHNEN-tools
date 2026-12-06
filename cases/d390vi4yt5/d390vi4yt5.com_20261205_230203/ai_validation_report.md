# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T09:51:03+07:00 WIB

# Pra-Audit Review — SUB-000032 (Tim MEKARA)

Berikut pemeriksaan tiap `item_code` terhadap bukti di dossier. Saya tidak memberi skor final; ini catatan kesiapan audit.

## Ringkasan cepat
- **Bukti kuat & konsisten:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, KLASTER_SIG2, KLASTER_3, KLASTER_10, LEGAL_CLAIM.
- **Perlu perhatian / klaim lemah:** ADS_REDIRECT, ADS_AUDIT, LEGAL_INCONSISTENT.
- **Potensi pelanggaran aturan:** tidak ada NIK/HP mentah — aman. Tapi ada beberapa inkonsistensi internal dossier yang bisa dipakai auditor untuk menggugurkan klaim.

---

## Pemeriksaan per item_code

**EVID_BASIC (Hal. 5) — OK**
Ada URL final, HTTP 200, SHA-256 body, screenshot ber-timestamp, header respons. Bukti memadai.

**EVID_ACTIVE (Hal. 5) — OK**
Header lengkap (CF-Ray, Server, X-Version), IP/ASN (Cloudflare 104.18.x), permalink arsip. Memenuhi "aktif saat diperiksa".

**EVID_KEYWORD (Hal. 6) — OK**
Kutipan verbatim memuat slot, casino, deposit, penarikan, cashback, RTP-adjacent (bonus/cashback), provider. Kata kunci terverifikasi.

**EVID_FINGERPRINT (Hal. 5) — OK**
Favicon mmh3 -1000792146, tenantId 6420371, app1.png, registrar Name.com, hosting Cloudflare. Memadai.

**LINK_ALT (Hal. 7) — OK**
Daftar mirror ≥2 (jauh lebih), dengan URL konkret. Memenuhi.

**KLASTER_SIG2 (Hal. 7) — OK**
≥2 kelas sinyal independen (konfigurasi tenantId + favicon/ikon + rantai 302). Memenuhi.

**KLASTER_3 (Hal. 7) — OK**
≥3 domain dengan ≥2 kelas sinyal, dedup rapi. Memenuhi.

**KLASTER_10 (Hal. 7) — OK, tapi cek cap**
14 domain terverifikasi (≥10). **Catatan:** klaim "cap klaster 20/20" di header tabel perlu dipastikan sesuai aturan milestone; isi bukti mendukung ≥10.

**ADS_REDIRECT (Hal. 10) — LEMAH / RISIKO**
- Judul klaim: "Rantai redirect **iklan** ke mirror (≤5 hop)". Yang didokumentasikan adalah rantai 302 **antar-domain klaster** (wp88804→seed, wp88802→c39vviy7, dst.), bukan redirect dari iklan/sponsored.
- `Redirect Hops Home` hanya berisi 1 entri (200), tidak menunjukkan rantai multi-hop.
- **Rekomendasi:** pastikan ada bukti eksplisit bahwa ini rantai redirect (bukan sekadar mirror), dan hop count terdokumentasi ≤5. Jika tidak ada komponen "iklan", pertimbangkan apakah klaim ini benar-benar terpenuhi atau hanya redirect teknis.

**ADS_AUDIT (Hal. 10) — LEMAH / RISIKO**
- Klaim: "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored".
- Bukti aktual: **tidak ditemukan** GA4/UA, GTM, Meta Pixel, maupun AdSense di DOM SPA. Yang ada hanya `window.__APP_CONFIG__` (tenantId, siteName, appIcon).
- **Ini kontradiksi langsung** antara dasar klaim ("lengkap") dan isi bukti ("tidak ditemukan"). Auditor bisa menolak klaim ini.
- **Rekomendasi:** turunkan narasi menjadi "audit pelacak dilakukan; hasil: tidak ada GA/GTM/Pixel/AdSense terdeteksi, hanya konfigurasi tenant" — atau lampirkan bukti pelacak affiliate/postback jika ada.

**LEGAL_CLAIM (Hal. 10) — OK**
Klaim lisensi Curaçao (WP888 N.V., reg. 18662, GLH-OCCHKTW0666862023), badge 18+, kontak — terdokumentasi verbatim. Memenuhi.

**LEGAL_INCONSISTENT (Hal. 10) — LEMAH (argumen tipis)**
- Dasar: klausul "tujuan hiburan / permainan sosial" kontradiktif dengan klaim lisensi Curaçao.
- **Kelemahan:** "hiburan semata / permainan sosial" adalah **boilerplate umum** situs judi (disclaimer), bukan bukti lisensi palsu. Auditor bisa menilai ini bukan inkonsistensi substansial.
- **Rekomendasi:** perkuat dengan bukti konkret — mis. verifikasi nomor lisensi GLH-OCCHKTW0666862023 di registry Curaçao (jika bisa), atau tunjukkan entitas/alamat fiktif. Tanpa itu, klaim SEMI ini berisiko gugur.

---

## Sinyal klaster tunggal / risiko klaster
- Klaster dibangun hampir seluruhnya dari **satu keluarga sinyal** (tenantId 6420371 + favicon/ikon + rantai 302). Secara teknis ini "≥2 kelas", tapi semuanya berasal dari **satu konfigurasi aplikasi yang sama** — bukan bukti independen lintas infrastruktur (mis. registrar/NS/hosting berbeda).
- **Risiko:** auditor ketat bisa menganggap ini "sinyal klaster tunggal yang dipecah". Mitigasi: tunjukkan bukti tambahan independen (mis. RDAP registrar sama, TLS SAN, crt.sh) — saat ini TLS SAN hanya menyebut `d390vi4yt5.com` dan crt.sh kosong di excerpt.

## Potensi pelanggaran aturan
- **Data pribadi:** aman — tidak ada NIK/HP mentah; hanya email ketua (kontak tim, bukan korban). Sesuai pernyataan integritas.
- **Inkonsistensi internal yang perlu dirapikan:**
  - Ringkasan menyebut "klaster eksklusif **15 domain**", tetapi `cluster_claim` berisi **14** dan tabel klaster 14 baris. Selisih 1 — rapikan agar tidak jadi celah audit.
  - `[SEC:PAY]` kosong ("Belum ada data instrumen pembayaran") padahal EVID_KEYWORD mengklaim "deposit/WD". Bukan pelanggaran, tapi lemah untuk narasi judol.
  - `[SEC:ACTION]` kosong (belum ada tiket abuse) — tidak wajib, tapi baseline sudah dicatat
