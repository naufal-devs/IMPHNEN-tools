# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T11:15:27+07:00 WIB

# Pra-Audit Review — SUB-000180 (Tim MEKARA)

Berikut pemeriksaan per item_code terhadap bukti di dossier. Saya **tidak** menetapkan skor final; ini hanya catatan kesiapan bukti.

## Ringkasan cepat
- **Kuat & didukung teks:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, KLASTER_SIG2, KLASTER_3, KLASTER_10, ADS_REDIRECT, ADS_AUDIT, LEGAL_CLAIM.
- **Perlu perhatian:** LEGAL_INCONSISTENT (klaim "lisensi palsu/entitas fiktif" tidak sepenuhnya terbukti dari teks).
- **Isu integritas:** pernyataan "tidak ada NIK/HP" — aman, tapi ada catatan kecil soal email kontak.

---

## Pemeriksaan per item

**EVID_BASIC (hal. 4)** — ✅ Didukung. Ada URL final HTTP 200, SHA-256 body, screenshot ber-timestamp, registrar/NS. Bukti memadai.

**EVID_ACTIVE (hal. 4)** — ✅ Didukung. Header respons (CF-RAY, Server cloudflare, Last-Modified), IP A, NS, registrar tercantum. Catatan: **ASN tidak eksplisit disebutkan** padahal klaim menyebut "IP, ASN". IP ada, ASN tidak terlihat di teks — sebaiknya tambahkan atau sesuaikan redaksi klaim.

**EVID_KEYWORD (hal. 5)** — ✅ Didukung kuat. Judul, daftar kata kunci (rtp, maxwin, deposit, withdraw, qris, togel, slot, dll.), kutipan verbatim, plus minimal deposit/withdraw. Solid.

**EVID_FINGERPRINT (hal. 4)** — ✅ Didukung. Registrar NameCheap, NS Cloudflare, favicon mmh3, TLS SAN, crt.sh. Framework/tema: disebut "template ubuy.com" — cukup, walau "framework" teknis (mis. generator) tidak eksplisit. Minor.

**LINK_ALT (hal. 6)** — ✅ Didukung. Daftar mirror ≥2 (wisslot.pages.dev, kotekote.xyz, capcipcup.space, dll.) dengan screenshot link alternatif. Memenuhi syarat.

**KLASTER_SIG2 (hal. 6)** — ✅ Didukung. Ada ≥2 kelas sinyal independen (NS kembar, redirect 301, amphtml, pixel). Memenuhi.

**KLASTER_3 (hal. 6)** — ✅ Didukung. ≥3 domain dengan ≥2 kelas sinyal, dedup tampak rapi (eTLD+1 dipisah). Memenuhi.

**KLASTER_10 (hal. 6)** — ⚠️ **Perlu verifikasi ketat.** Klaim "≥10 domain terverifikasi". Daftar di teks: wisslot.com, wisslot.pages.dev, kotekote.xyz, capcipcup.space, burungtapir.xyz, gendutwin.global, gendutwin.space, gendutwinsatu.online, gendutsatu.pages.dev, payamekarfarmayan.com = **10 domain**. Namun:
  - `cluster_claim` di JSON hanya berisi **8** (tidak memuat `gendutsatu.pages.dev` dan `wisslot.com` seed). **Ketidaksesuaian antara cluster_claim JSON dan narasi hal. 6.** Ini bisa memicu pertanyaan auditor soal konsistensi.
  - `wisslot.pages.dev` dan `gendutsatu.pages.dev` adalah subdomain `pages.dev` — pastikan aturan eTLD+1/dedup mengizinkan hitungan ini sebagai domain anggota terpisah. Jika aturan menghitung `pages.dev` sebagai satu eTLD+1, angka bisa turun. **Risiko klaim lemah.**

**ADS_REDIRECT (hal. 9)** — ✅ Didukung. Rantai `burungtapir.xyz/gwin (301) → gendutwin.global/register (200)` terdokumentasi, 1 hop (≤5). Memenuhi. Catatan: disebut "redirect iklan" — rantai ini lebih tepat "shortlink/redirect", bukan iklan berbayar; pastikan definisi item cocok.

**ADS_AUDIT (hal. 9)** — ⚠️ **Sebagian.** Klaim "audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored". Teks menunjukkan: **GA kosong, GTM kosong** di tabel, hanya disebut GTM-KFBPZ6R berasal dari template ubuy (bukan milik GENDUTWIN), Meta Pixel (3) + TikTok Pixel ada. **GA/GTM tidak terkonfirmasi sebagai milik situs** — justru dinyatakan "GA4/AdSense tidak ditemukan". Jika item mensyaratkan GA/GTM hadir, ini **klaim lemah**. Pixel & affiliate/shortlink tracking kuat.

**LEGAL_CLAIM (hal. 9)** — ✅ Didukung. Dijelaskan seed menyalin markup ubuy.com; portal GENDUTWIN tidak mencantumkan badan hukum/izin. Dokumentasi klaim legal ada. Catatan: "badge 18+" dan "kontak resmi" tidak eksplisit disebut — pastikan item tidak mewajibkan keduanya.

**LEGAL_INCONSISTENT (hal. 9)** — ⚠️ **Klaim lemah / berisiko.** Item ini SEMI dan menuntut "inkonsistensi terbukti (lisensi palsu, entitas/alamat fiktif)". Teks hanya menyatakan portal **tidak mencantumkan** badan hukum/izin — itu **absen**, bukan **inkonsistensi/pemalsuan**. Belum ada bukti "lisensi palsu" atau "entitas fiktif" secara eksplisit. **Perlu bukti tambahan** (mis. badge lisensi yang diklaim tapi tak terdaftar, atau alamat yang tak cocok) atau turunkan redaksi menjadi "tidak ada klaim legal yang dapat diverifikasi".

---

## Isu integritas & aturan
- **NIK/HP korban:** ✅ Tidak ada NIK/HP mentah di dossier. Aman.
- **Email kontak `eralsadewa85@gmail.com`:** ini email ketua tim (bukan korban), jadi wajar. Tidak melanggar aturan privasi korban.
- **Konsistensi cluster_claim vs narasi:** seperti dicatat, JSON (8 domain) ≠ narasi (10 domain). **Rapikan** agar auditor tidak menganggap klaim KLASTER_10 overclaim.
- **Pernyataan "seluruh klaim diverifikasi manual":** baik, tapi pastikan ADS_AUDIT & LEGAL_INCONSISTENT memang lolos verifikasi manual, karena teksnya paling tipis.

## S
