# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T02:11:59+07:00 WIB

# Pra-Audit Review — SUB-000047 (MEKARA)

Ringkas: sebagian besar klaim inti punya dukungan tekstual yang wajar, tetapi ada **beberapa klaim yang lemah/tidak terbukti di dossier** dan **satu masalah konsistensi serius** pada klaster. Berikut per item.

---

## 1. Klaim yang didukung dengan baik

| item_code | Status | Catatan |
|---|---|---|
| EVID_BASIC | ✅ Didukung | HTTP 200, screenshot ber-timestamp, SHA-256 body, favicon mmh3 ada di Hal. 5. |
| EVID_ACTIVE | ✅ Didukung | Header respons, IP A, NS Cloudflare, registrar NameCheap, CF-RAY ada. |
| EVID_KEYWORD | ✅ Didukung | Kata kunci (deposit, maxwin, rtp, slot, togel, wd), RTP, min dep/WD, pasaran togel, kutipan verbatim — Hal. 6. |
| EVID_FINGERPRINT | ✅ Didukung | PHP/8.3.37, Cloudflare, NameCheap, favicon, GA/GTM — Hal. 5. |
| LINK_ALT | ✅ Didukung | ≥2 mirror (ketuaslotsultan.com, /amp, cuantajir, jawara, APK) — Hal. 7. |
| KLASTER_SIG2 | ✅ Didukung (secara struktur) | Ada ≥2 kelas sinyal (NS, favicon, GA/GTM, LiveChat, redirect). |
| ADS_AUDIT | ✅ Didukung | GA, GTM, joiboy.ink affiliate/Telegram/WA tercatat — Hal. 11. |
| ADS_STORE | ✅ Didukung | APK ketuaslot1.apk (8.103.194 byte) di fffiiillleee.com — Hal. 11. |

---

## 2. Klaim LEMAH / perlu diperkuat

### ⚠️ KLASTER_3 & KLASTER_10 — **masalah utama: sinyal tidak independen**
Dossier mengklaim "≥2 kelas sinyal independen" untuk **setiap** domain anggota, tetapi yang sebenarnya ditampilkan untuk 12 dari 14 domain anggota **identik kata-per-kata**:

> `ns_cloudflare_hayes_lana_dan_favicon_b5a63d8a9daa, tracker_ga_G_P0M9KZCBD8_gtm_MG9CTMKL, livechat_19408984_dan_apk_fffiiillleee, rantai_301_mirror_ketuaslot_ke_ketuaslotsultan`

Ini adalah **satu set sinyal yang sama** yang di-copy ke semua domain. Secara teknis ini masih "≥2 kelas" (NS ≠ favicon ≠ GA ≠ LiveChat), jadi **secara aturan lolos**, tetapi:

- **Risiko "sinyal klaster tunggal"**: NS Cloudflare hayes/lana + favicon + GA/GTM + LiveChat semuanya bisa berasal dari **satu operator/template yang sama**. Jika auditor menganggap ini satu keluarga sinyal (bukan independen), KLASTER_SIG2 bisa diperdebatkan.
- **Bukti konkret per-domain tipis**: untuk 12 domain, "Nilai Bukti Konkret" hanya menyebut "Hop aktif HTTP 301 dalam rantai mirror" — **tidak ada bukti unik per domain** (mis. status HTTP individual, timestamp, atau screenshot per domain). Hanya seed, sultan, cuantajir, dan jawara yang punya bukti spesifik.
- **KLASTER_10** secara angka terpenuhi (14 domain + seed = 15), tetapi **kualitas verifikasi per-domain** lemah. Rekomendasi: tambahkan tabel status HTTP per domain + timestamp, atau screenshot minimal untuk beberapa domain yang tidak di-hop.

### ⚠️ ADS_REDIRECT — **klaim "rantai redirect iklan" tidak sepenuhnya terbukti**
- Yang terdokumentasi adalah redirect **mirror** (jawara → sultan) dan redirect **deposit** (deposit → deposit-qris → login), serta redirect **joiboy.ink → Telegram**.
- **Tidak ada bukti "redirect iklan"** dalam arti iklan berbayar (mis. Google Ads/klik iklan → mirror). Yang ada adalah redirect internal/affiliate. Jika rubric ADS_REDIRECT mensyaratkan "rantai redirect iklan", ini **lemah** — perlu klarifikasi apakah redirect affiliate/Telegram dihitung sebagai "iklan".
- Hop count: jawara → sultan = 2 hop (≤5 ✅), deposit chain = 3 hop (≤5 ✅). Secara hop aman.

### ⚠️ EVID_KEYWORD — screenshot bukti judol memakai domain lain
Screenshot bukti judol/promo/RTP di Hal. 6 diambil dari **`https://ketuaslotsultan.com/amp`**, bukan dari seed `ketuaslotnusantara.com`. Ini **bisa diterima** (sultan adalah mirror identik & target canonical), tetapi **harus dijelaskan eksplisit** di dossier bahwa screenshot dari mirror karena konten identik. Tanpa penjelasan, auditor bisa menandai "bukti bukan dari seed".

### ⚠️ [SEC:PAY] — kontradiksi dengan ringkasan
- Ringkasan (Hal. 1) menyebut **"rute deposit QRIS (/deposit-qris)"** dan **"Minimal Deposit Rp 10.000, Minimal WD Rp 50.000"**.
- Namun [SEC:PAY] menyatakan: **"Tidak disebutkan — Teks hanya menampilkan bagian 'Cara Pembayaran' tanpa rincian bank/e-wallet/QRIS/VA"**.
- **Ini kontradiksi internal.** Jika QRIS tidak terverifikasi di halaman deposit, klaim QRIS di ringkasan harus dilunakkan atau diberi bukti (screenshot /deposit-qris). Ini bukan item_code langsung, tapi memengaruhi kredibilitas EVID_KEYWORD & ADS_REDIRECT (rute QRIS).

---

## 3. Potensi pelanggaran aturan

### ✅ Data pribadi korban — AMAN
- Tidak ada NIK/HP/kredensial korban. Yang muncul hanya email ketua tim (`eralsadewa85@gmail.com`) — itu **kontak peserta**, bukan data korban. Aman.
- Cookie `PHPSESSID` di header adalah sesi server, bukan data pribadi. Aman.

### ⚠️ Penggunaan AI — perlu kehati-hatian
- Model `deepseek-v4.1-flash:uncensored` digunakan untuk ekstraksi, klasifikasi, ringkasan, **dan "tinjauan konsistensi pra-audit"**. Dossier sudah menyatakan "seluruh klaim diverifikasi manual" — **pertahankan pernyataan ini**, karena jika ada klaim yang hanya berasal dari AI tanpa verifikasi manual, itu risiko. Secara umum aman karena ada disclaimer.

### ⚠️ Klaim
