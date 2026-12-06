# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T06:19:03+07:00 WIB

# Pra-Audit Review — SUB-000178 (Tim MEKARA)

## Ringkasan
Secara umum dossier ini **cukup kuat** untuk klaim kategori `judol` dan sebagian besar item_code punya jejak bukti di teks. Namun ada **beberapa klaim yang lemah/tidak terdukung penuh** dan **satu potensi masalah integritas** (placeholder `[REDACTED]` di kutipan verbatim). Berikut rincian per item.

---

## Pemeriksaan per item_code

| item_code | Bukti di dossier? | Catatan |
|---|---|---|
| **EVID_BASIC** | ✅ Hal. 5 | HTTP 200, SHA-256 body, screenshot ber-timestamp, registrar. **Kuat.** |
| **EVID_ACTIVE** | ✅ Hal. 5 | Header respons, IP, ASN (Cloudflare), NS. **Kuat.** |
| **EVID_KEYWORD** | ⚠️ Hal. 7 | Kata kunci judol ada (judi bola, togel, slot, RTP disebut di tabel klaim). **Tapi**: "RTP", "deposit/WD", "bonus", "pasaran" diklaim di tabel item, sedangkan di kutipan verbatim Hal. 7 yang benar-benar muncul hanya "judi bola, togel, slot, mix parlay, poker, promo, dana, ovo, gopay". **RTP/deposit/WD/bonus/pasaran tidak terlihat verbatim** di excerpt. → **Klaim lemah, perlu bukti tambahan.** |
| **EVID_FINGERPRINT** | ✅ Hal. 5 | Favicon mmh3, NS Cloudflare, registrar NameCheap, framework (Bpx-Id header). **Kuat.** |
| **LINK_ALT** | ✅ Hal. 8 | ≥2 mirror terdaftar (topbolaku, topbola18, topbolapromo, amptopbola). **Kuat.** |
| **KLASTER_SIG2** | ✅ Hal. 8 | ≥2 kelas sinyal independen (GA/Pixel + NS + canonical/301). **Kuat.** |
| **KLASTER_3** | ⚠️ Hal. 8 | 4 domain anggota terdaftar. **Tapi perhatikan**: kelas sinyal yang dilaporkan **identik untuk semua domain** (GA, Pixel, NS, canonical/301, tautan). Ini bukan masalah fatal, tapi **risiko "sinyal klaster tunggal"**: GA + Pixel + NS Cloudflare apollo/nova bisa jadi satu ekosistem yang sama. Yang benar-benar membedakan adalah **rel=canonical & 301 & tautan DOM** — itu kelas independen. Secara teknis memenuhi ≥2 kelas, **tapi dedup perlu diperjelas**: apakah `topbolaku.com` dan `topbola18.com` benar-benar domain berbeda atau hanya redirect target? `topbola18.com` → 301 → `topbolaku.com`; keduanya tetap eTLD+1 berbeda, jadi **sah sebagai anggota klaster**, namun nilai tambahnya rendah karena hanya hop redirect. **Saran: pastikan tidak double-count.** |
| **ADS_REDIRECT** | ⚠️ Hal. 11 | Rantai redirect yang terdokumentasi hanya `topbola18.com → 301 → topbolaku.com` (2 hop). **Ini redirect kanonik/mirror, bukan "redirect iklan".** Item ini bernama **ADS_REDIRECT** — apakah rantai 301 antar-mirror memenuhi definisi "rantai redirect iklan"? **Berpotensi mismatch definisi.** Perlu dicek rubrik: jika ADS_REDIRECT mensyaratkan redirect dari iklan/sponsored/affiliate, maka bukti ini **lemah**. |
| **ADS_AUDIT** | ⚠️ Hal. 11 | GA, Pixel, TikTok Analytics, rebrand.ly tercatat. **Tapi**: AdSense kosong, GTM kosong, "affiliate/sponsored" hanya diwakili rebrand.ly (shortlink, bukan bukti afiliasi eksplisit). **Audit pelacak belum "lengkap"** sesuai klaim item ("GA/GTM/Pixel/affiliate/sponsored"). → **Klaim lemah; GTM & AdSense kosong sebaiknya tidak diklaim "lengkap".** |
| **LEGAL_CLAIM** | ✅ Hal. 11 | Badge 18+ verbatim (`<li><span>18+</span></li>`), copyright, tanpa badan hukum/nomor lisensi. **Kuat & jujur** (mengakui tidak ada lisensi). |

---

## ⚠️ Potensi Pelanggaran Aturan / Integritas

1. **Placeholder `[REDACTED]` di kutipan verbatim (Hal. 7).**
   Kutipan berisi `[REDACTED] topbolaofficial Contact Official Topbola cs_topbola CS_TopBola [REDACTED]`. Ini **bukan teks asli halaman** — ada penyuntingan. Meski kecil, **bertentangan dengan Pernyataan Integritas** ("tanpa memodifikasi DOM"). Jika `[REDACTED]` menutupi nomor HP/CS (bukan NIK/HP korban), itu **boleh** — tapi harus dijelaskan. **Rekomendasi: ganti dengan teks asli atau beri anotasi eksplisit "disunting untuk menyembunyikan kontak CS publik".**

2. **Data pribadi korban (NIK/HP).**
   Tidak ada NIK/HP korban mentah di excerpt. Kontak yang muncul (`eralsadewa85@gmail.com`, `cs_topbola`, `topbolaofficial`) adalah **kontak operator/CS**, bukan korban. ✅ **Aman.** Namun pastikan `[REDACTED]` tadi memang menyembunyikan nomor CS, bukan data lain.

3. **Klaim "Total 19 poin / cap 19/20"** di ringkasan tidak bisa diverifikasi dari excerpt — hanya 10 item_code yang tercantum. **Pastikan milestone ACT_* yang diklaim memang punya bukti** (di excerpt, `[SEC:ACTION]` menyatakan "Belum ada tindakan/tiket abuse" — jadi **jangan klaim poin ACT_* jika belum ada tiket**).

4. **`[SEC:PAY]` kosong** ("Belum ada data instrumen pembayaran"). Padahal ringkasan menyebut kanal DANA/OVO/GOPAY. **Inkonsistensi**: klaim pembayaran ada di narasi tapi section PAY kosong. Tidak masuk item_code manapun, tapi **melemahkan kredibilitas** jika ada item terkait pembayaran.

---

## Sinyal Klaster Tunggal — Peringatan
Semua 4 domain anggota memakai **kombinasi sinyal yang persis sama** (GA G-VS784E6NH3, Pixel 2045433276281851, NS apollo/nova, canonical
