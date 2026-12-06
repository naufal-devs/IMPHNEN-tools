# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T10:48:43+07:00 WIB

# Pra-Audit Review — SUB-000038 (MEKARA)

Berikut pemeriksaan tiap `item_code` terhadap bukti di dossier. **Catatan: ini bukan skor final** — keputusan tetap di tangan peserta.

## Ringkasan Cepat
- **Bukti kuat & konsisten:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, ADS_REDIRECT
- **Perlu perhatian / klaim lemah:** KLASTER_SIG2, KLASTER_3, ADS_AUDIT, LEGAL_CLAIM, LEGAL_INCONSISTENT
- **Potensi pelanggaran aturan:** tidak ditemukan NIK/HP mentah — aman. Namun ada beberapa isu konsistensi internal.

---

## Pemeriksaan Per Item

### ✅ EVID_BASIC (Hal. 3) — CUKUP
Screenshot ber-timestamp (2026-12-05T23:06:02+07:00), HTTP 200, SHA-256 body, favicon mmh3. Bukti dasar lengkap.

### ✅ EVID_ACTIVE (Hal. 3) — CUKUP
Header respons lengkap (CF-RAY, Server cloudflare), IP A (104.21.62.111 / 172.67.223.90), NS, registrar NameCheap. **Catatan kecil:** klaim menyebut "permalink arsip" tetapi di excerpt tidak terlihat URL arsip (mis. Wayback). Pastikan ada di halaman penuh.

### ✅ EVID_KEYWORD (Hal. 4) — CUKUP
Kutipan verbatim kuat: "mix parlay", "togel", "4D X 10.000", "MINIMAL DP RP 10.000", "MINIMAL WD RP 25.000". Elemen judol jelas.

### ✅ EVID_FINGERPRINT (Hal. 3) — CUKUP
Registrar, NS, hosting (Cloudflare), favicon hash. **Catatan:** "framework/tema/vendor" disebut di tabel klaim tapi tidak eksplisit di excerpt — pastikan ada di halaman 3 penuh.

### ✅ LINK_ALT (Hal. 5) — CUKUP
≥2 mirror terdaftar (pages.dev, lnkshort.net, gelasprofit.com/.fit, gelastogelup.com). Memenuhi syarat.

### ⚠️ KLASTER_SIG2 (Hal. 5) — LEMAH / PERLU PERBAIKAN
**Masalah utama:** kolom "Kelas Sinyal Independen" **identik untuk semua domain** — teksnya sama persis (canonical + redirect 301 + pixel/livechat). Ini bukan bukti ≥2 kelas *independen*; ini satu narasi yang di-copy ke tiap baris.

- Sinyal yang benar-benar independen per domain seharusnya berbeda kelas (mis. DNS/registrar vs. konten vs. tracking ID vs. TLS).
- **Risiko:** auditor bisa menilai ini sebagai **sinyal klaster tunggal** (satu keluarga bukti: tautan/redirect) yang diulang, bukan dua kelas berbeda.
- **Saran:** pisahkan eksplisit — mis. Kelas A: infrastruktur (registrar/NS berbeda per domain: camilo/meilani vs michelle/yichun vs alberto/nelly — ini justru bukti bagus!), Kelas B: konten/tracking (pixel 885388509470907, LiveChat 18147276). Data NS yang berbeda-beda itu **aset kuat** yang saat ini terkubur.

### ⚠️ KLASTER_3 (Hal. 5) — LEMAH
Syarat: ≥3 domain dengan ≥2 kelas sinyal, dedup rapi. Secara jumlah domain terpenuhi (6 domain). **Tapi** karena masalah yang sama dengan KLASTER_SIG2 (kelas sinyal tidak benar-benar terpisah), klaim "≥2 kelas" berisiko gugur. Perbaiki pemisahan kelas seperti di atas.

### ✅ ADS_REDIRECT (Hal. 7) — CUKUP
Rantai redirect terdokumentasi jelas: `lnkshort.net/gelaslogin1 (301) → gelasprofit.com (200)` dan `/gelaslogin2 (301) → gelasprofit.fit (200)`. Hanya 1 hop, jauh di bawah batas 5. **Catatan:** "Home" hops hanya berisi seed (200) tanpa redirect — pastikan tidak diklaim sebagai rantai iklan.

### ⚠️ ADS_AUDIT (Hal. 7) — LEMAH
Klaim: "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored". **Kenyataan di excerpt:** "GA4, GTM, dan Google AdSense **tidak ditemukan** pada DOM." Yang ada hanya Meta Pixel + LiveChat + shortlink tracking.

- Ini **bukan** audit "lengkap" — ini audit yang menyatakan ketidakhadiran. Tergantung rubrik: jika item menuntut keberadaan GA/GTM/Pixel, maka GA/GTM kosong bisa jadi celah.
- **Saran:** perjelas bahwa "lengkap" = *didokumentasikan ada/tidaknya*, bukan *semua ada*. Jika rubrik mensyaratkan minimal Pixel + satu lagi, Anda aman (Pixel + LiveChat). Jika mensyaratkan GA/GTM, klaim ini rapuh.

### ⚠️ LEGAL_CLAIM (Hal. 7) — LEMAH
Klaim: "lisensi, ToS, badge 18+, kontak resmi didokumentasikan". **Di excerpt hanya terlihat:** "link resmi agen bola; SITUS AGEN TOGEL AMAN DAN TERPERCAYA".

- **Tidak terlihat** badge 18+, ToS, atau kontak resmi eksplisit di kutipan.
- **Risiko:** klaim melebihi bukti yang ditampilkan. Pastikan halaman 7 penuh benar-benar memuat keempat elemen, atau turunkan klaim ke yang benar-benar ada.

### ⚠️ LEGAL_INCONSISTENT (Hal. 7) — LEMAH / BERISIKO
Kelas SEMI (3 poin). Klaim: "lisensi palsu, entitas/alamat fiktif". **Di excerpt tidak ada bukti inkonsistensi eksplisit** — tidak ada perbandingan lisensi vs. registrar, tidak ada alamat yang dipertentangkan.

- **Risiko tinggi:** ini klaim SEMI yang butuh bukti konkret. Tanpa contoh (mis. "mengklaim lisensi X tapi tidak terdaftar", atau "alamat kantor berbeda antar halaman"), auditor bisa menolak.
- **Saran:** tambahkan satu bukti inkonsistensi spesifik, atau pertimbangkan menarik klaim ini.

---

## Isu Lintas-Item

1. **Konsistensi klaster:**
