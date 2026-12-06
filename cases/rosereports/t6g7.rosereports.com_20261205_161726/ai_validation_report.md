# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T09:40:23+07:00 WIB

# Pra-Audit Review — SUB-000010 (Tim MEKARA)

Berikut pemeriksaan tiap `item_code` terhadap bukti di dossier. Saya **tidak** menetapkan skor; ini hanya catatan kesesuaian bukti.

## Ringkasan cepat
- **Bukti kuat & sesuai:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, KLASTER_SIG2, KLASTER_3, KLASTER_10, LEGAL_CLAIM
- **Perlu perhatian / klaim lemah:** LINK_ALT, ADS_AUDIT, LEGAL_INCONSISTENT
- **Potensi pelanggaran aturan:** tidak ada NIK/HP mentah — aman. Tapi ada **inkonsistensi internal** di dossier (lihat bawah).

---

## Per item

**EVID_BASIC (hal. 4)** — ✅ Didukung. HTTP 200, SHA-256 body, screenshot ber-timestamp, registrar Name.com. Memadai.

**EVID_ACTIVE (hal. 4)** — ✅ Didukung. Header respons lengkap (CF-Ray, X-Version, dll.), NS Cloudflare, IP/ASN via Cloudflare. Catatan kecil: **IP/ASN eksplisit tidak tertulis di teks** (hanya "A:" kosong dan NS). Kalau rubric mensyaratkan IP/ASN tercetak, ini titik lemah — sebaiknya pastikan halaman 4 benar-benar memuatnya.

**EVID_KEYWORD (hal. 5)** — ✅ Didukung kuat. Judul "SLOT ONLINE GACOR & TERPERCAYA", kutipan verbatim deposit/bonus/provider, daftar kata kunci. Solid.

**EVID_FINGERPRINT (hal. 4)** — ✅ Didukung. Favicon mmh3 1486990168, tenantId 4554756, ikon S3 identik, registrar/CDN. Kuat.

**LINK_ALT (hal. 6)** — ⚠️ **Klaim lemah.** Dossier mencantumkan daftar mirror (≥2 terpenuhi secara jumlah), **tetapi** bukti konkret per-domain untuk link alternatif sebagian besar berupa "screenshot CDP 34R.vip identik" — bukan verifikasi bahwa halaman itu benar-benar memuat tautan alternatif. Screenshot yang dirujuk hanya `34r33.com`. Pastikan halaman 6 memang menampilkan elemen link alternatif (bukan sekadar daftar URL di teks dossier).

**KLASTER_SIG2 / KLASTER_3 / KLASTER_10 (hal. 6)** — ⚠️ **Sinyal klaster tampak tidak independen.** Ketiga "kelas sinyal" yang diklaim (tenantId, favicon/ikon S3, pola penamaan+NS) pada praktiknya **berasal dari satu sumber konfigurasi yang sama** (`window.__APP_CONFIG__` + aset S3 tenant 4554756). Ini berisiko dianggap **single-cluster signal** yang dipecah jadi tiga. 
- KLASTER_10 secara jumlah (12 domain) terpenuhi, tapi **kualitas independensi sinyal** perlu diperkuat — misalnya bukti NS/registrar yang benar-benar berbeda per domain (Dynadot vs Name.com) atau TLS SAN terpisah.
- Catatan: teks menyebut "NS penny/stan" untuk seri 34r22–99, sementara seed memakai "james/margot". Perbedaan NS ini **justru bisa jadi sinyal independen yang baik** — tapi belum dieksplisitkan sebagai kelas terpisah.

**ADS_AUDIT (hal. 9)** — ⚠️ **Berpotensi tidak memenuhi definisi "audit pelacak lengkap".** Dossier secara eksplisit menyatakan GA/GTM/Pixel/AdSense **tidak ditemukan**. Yang dijadikan "audit" adalah identitas konfigurasi `window.__APP_CONFIG__` (tenantId/siteName/logo). Itu **bukan pelacak iklan**. Jika rubric ADS_AUDIT mensyaratkan keberadaan pelacak (GA/GTM/Pixel/affiliate), klaim ini lemah — yang ada hanyalah "audit negatif + identitas konfigurasi". Pertimbangkan apakah itu cukup atau turunkan ekspektasi.

**LEGAL_CLAIM (hal. 9)** — ✅ Didukung. Kutipan verbatim entitas 34R N.V., reg. 18662, alamat Curaçao, nomor lisensi GLH-OCCHKTW0666862023. Memadai. (Badge 18+ dan kontak resmi tidak terlihat eksplisit — kalau rubric mensyaratkannya, tambahkan.)

**LEGAL_INCONSISTENT (hal. 9)** — ⚠️ **Argumen inkonsistensi agak tipis.** Yang diklaim: klausul "permainan sosial/hiburan semata" kontradiktif dengan deposit/penarikan uang asli. Ini argumen wajar, **tapi**:
- Kutipan klausul "permainan sosial/hiburan semata" **tidak muncul verbatim** di bagian [SEC:JUDOL] maupun [SEC:ADS] — hanya disebut di Ringkasan. Perlu dipastikan kutipan aslinya ada di halaman 9.
- Klaim "lisensi palsu / entitas fiktif" (definisi rubric) **tidak dibuktikan** — yang dibuktikan hanya kontradiksi sosial-vs-uang. Kalau rubric LEGAL_INCONSISTENT mensyaratkan "lisensi palsu/entitas fiktif", bukti ini belum menyentuhnya.

---

## Potensi pelanggaran aturan / integritas
- ✅ **Tidak ada NIK/HP/kredensial mentah** — pernyataan integritas konsisten dengan isi dossier. Aman.
- ⚠️ **Inkonsistensi internal dossier** yang bisa mengganggu auditor:
  1. Ringkasan menyebut "klaster 12 domain", tetapi `cluster_claim` hanya berisi **11 domain** (seed + 10). Seed `t6g7.rosereports.com` tidak masuk array `cluster_claim` padahal dihitung di narasi. Perjelas apakah seed termasuk klaster atau tidak.
  2. Ringkasan menyebut seri "34r22..99 memakai NS penny/stan", tapi tabel juga menempelkan sinyal NS/registrar Dynadot ke **semua** domain termasuk yang Name.com. Perlu dedup yang lebih rapi agar tidak terkesan sinyal di-copy-paste.
  3. [SEC:PAY] kosong ("Belum ada data instrumen pembayaran") — tidak diklaim sebagai item, jadi tidak masalah, tapi mengurangi kekuatan narasi deposit/WD.

## Rekomendasi (bukan skor)
1. **LINK_ALT** — lampirkan bukt
