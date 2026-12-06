# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T09:31:15+07:00 WIB

# Pra-Audit Review — SUB-000164 (MEKARA)

## Ringkasan
Dossier cukup rapi dan metodologis, tetapi **beberapa klaim tidak didukung bukti yang memadai** pada halaman yang dirujuk. Ada juga **satu klaim yang berpotensi tidak memenuhi syarat definisi item** dan **satu klaim yang secara eksplisit dibantah oleh teks dossier sendiri**. Berikut rincian per item.

---

## Temuan per item_code

### ✅ EVID_BASIC (Hal. 3) — Didukung
Ada status HTTP 200, screenshot ber-timestamp, header respons, SHA-256 body. Memadai.

### ✅ EVID_ACTIVE (Hal. 3) — Didukung
Header, IP (104.21.54.105 / 172.67.138.48), ASN/Cloudflare, CF-RAY, timestamp. **Catatan kecil:** klaim menyebut "permalink arsip" tetapi di dossier tidak terlihat URL arsip (mis. Wayback/archive.today). Jika arsip tidak benar-benar ada, klaim ini sedikit overclaim — sebaiknya dicek.

### ✅ EVID_KEYWORD (Hal. 4) — Didukung
Kata kunci judol (slot, dana, qris, rtp, maxwin, wd, deposit, bonus new member) terverifikasi verbatim. Kuat.

### ✅ EVID_FINGERPRINT (Hal. 3) — Didukung
Registrar (NameCheap), NS Cloudflare, favicon mmh3, TLS SAN. Memadai. **Catatan:** "framework/tema/vendor" disebut di dasar klaim, tetapi yang tampak hanya CSS Samsung (`/tulip/css/samsung/style*.css`) — tidak ada bukti framework (mis. WordPress/Next.js). Tidak fatal, tapi dasar klaim sedikit lebih luas dari bukti.

### ⚠️ LINK_ALT (Hal. 5) — **Lemah / berisiko**
Klaim: "Halaman link alternatif dengan **≥2 mirror**." Yang tercantum sebagai "Link Alternatif / Mirror":
- `https://www.halterofiliamadrid.com/` (domain seed itu sendiri)
- `https://estetiktulip.halterofiliamadrid.com/` (subdomain dari seed)
- `https://hey.link/tulip189.resmi` (shortlink pihak ketiga)

**Masalah:** dua dari tiga entri adalah **domain/subdomain yang sama (eTLD+1 = halterofiliamadrid.com)**. Dossier sendiri menyatakan "seluruh subdomain berbagi eTLD+1 … tanpa domain klaster lain." Jadi "≥2 mirror" di sini secara teknis hanya **1 domain + 1 shortlink**. Jika aturan LINK_ALT mensyaratkan mirror domain berbeda, klaim ini **tidak memenuhi syarat**. Perlu klarifikasi definisi "mirror" pada rubric.

### ⚠️ KLASTER_SIG2 (Hal. 5) — **Sinyal klaster tunggal**
Klaim: "≥2 sinyal dari ≥2 kelas independen." Yang didaftarkan:
1. brand_cloaking (tampilan toko Samsung)
2. amphtml → estetiktulip + hey.link
3. pelacak GTM-MF22MZFN

**Masalah:** ketiganya berasal dari **satu domain (halterofiliamadrid.com)** dan pada dasarnya menggambarkan **satu fenomena** (cloaking + funnel). Tidak ada domain klaster lain yang terkonfirmasi aktif — dossier sendiri mengakui ini dan menempatkan submission sebagai `02_independen`. Jadi "≥2 kelas independen" secara harfiah terpenuhi (cloaking ≠ tracker ≠ redirect), **tetapi** jika rubric KLASTER_SIG2 dimaksudkan untuk mengonfirmasi **klaster lintas-domain**, klaim ini **tidak valid** — dan itu konsisten dengan `cluster_claim: []`. **Rekomendasi:** pastikan rubric mengizinkan sinyal intra-domain; jika tidak, turunkan/lepas klaim ini.

### ⚠️ ADS_REDIRECT (Hal. 7) — **Lemah**
Klaim: "Rantai redirect **iklan** ke mirror terdokumentasi (≤5 hop)." Yang ada hanya:
```
halterofiliamadrid.com/ (301) → www.halterofiliamadrid.com/ (200)
```
Ini **redirect kanonik HTTP biasa (apex→www)**, bukan "rantai redirect iklan ke mirror." Tidak ada hop iklan (mis. ke `hey.link/tulip189.resmi`) yang didokumentasikan sebagai bagian rantai. **Klaim ini overclaim** — bukti mendukung "redirect kanonik", bukan "redirect iklan ke mirror."

### ⚠️ ADS_AUDIT (Hal. 7) — **Sebagian didukung, sebagian dibantah sendiri**
Klaim: "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored."
Dossier menyatakan: GTM-MF22MZFN ada; **"GA4, Meta Pixel, dan Google AdSense tidak ditemukan pada DOM."** Jadi "lengkap" hanya berlaku untuk **GTM saja**. Jika rubric ADS_AUDIT mensyaratkan minimal GA/GTM **plus** Pixel/affiliate, klaim ini **tidak memenuhi**. Jika cukup "audit dilakukan + GTM terdokumentasi", bisa lolos. **Perlu klarifikasi rubric.**

### ⚠️ LEGAL_CLAIM (Hal. 7) — **Lemah**
Klaim: "Klaim lisensi, ToS, badge 18+, kontak resmi didokumentasikan."
Yang benar-benar ada: tautan `shop.samsung.com/id/cart`, CSS Samsung, menu `/id/info/privacy/`. **Tidak ada badge 18+, tidak ada ToS eksplisit, tidak ada kontak resmi** yang disebut. Yang ada hanyalah **elemen UI toko Samsung yang di-cloaking** — itu lebih tepat masuk ke EVID_FINGERPRINT/brand cloaking, bukan "klaim legal." **Klaim ini tipis.**

### ⚠️ LEGAL_INCONSISTENT (Hal. 7) — **Berisiko / perlu bukti eksplisit**
Klaim: "Inkonsistensi klaim terbukti (lisensi palsu, entitas/alamat fiktif)."
Dossier hanya menyatakan: *"Tidak mencantumkan badan hukum berizin, nomor izin PSE, ataupun otoritas resmi."* Itu adalah **ketiadaan klaim**, bukan **inkonsistensi**. Untuk membuktikan "inkonsistensi" biasanya perlu kontras eksplisit (mis. mengklaim "licensed by X" padahal X tidak ada, atau alamat fiktif). Di sini tidak ada klaim lisensi sama sekali → sulit disebut "inkonsisten." **Klaim ini paling rentan ditolak** kecuali rubric mengizinkan "ketiadaan lisensi resmi" sebagai bentuk inkonsist
