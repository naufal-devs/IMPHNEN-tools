# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T01:27:00+07:00 WIB

# Pra-Audit Review — SUB-000048 (MEKARA)

Ringkas: klaim inti (EVID_*, LINK_ALT, KLASTER_*) **didukung kuat** oleh dossier. Namun ada **beberapa klaim lemah / berisiko** yang perlu Anda putuskan sendiri sebelum submit. Saya tidak memberi skor final.

---

## 1. Klaim yang buktinya KUAT (aman)

| item_code | Status | Catatan |
|---|---|---|
| EVID_BASIC | ✅ Kuat | HTTP 200, screenshot ber-timestamp, SHA-256 body, header lengkap (Hal. 5). |
| EVID_ACTIVE | ✅ Kuat | IP, NS, registrar, header, favicon mmh3 tercatat (Hal. 5). |
| EVID_KEYWORD | ✅ Kuat | Kutipan verbatim "slot gacor", "deposit/withdraw", "RTP", "togel" (Hal. 6). |
| EVID_FINGERPRINT | ✅ Kuat | Next.js, Cloudflare, registrar, favicon hash (Hal. 5). |
| LINK_ALT | ✅ Kuat | ≥2 mirror eksplisit + 14 tautan heylink (Hal. 7). |
| KLASTER_SIG2 | ✅ Kuat | ≥2 kelas sinyal independen (NS + favicon + tracker + canonical) (Hal. 7). |
| KLASTER_3 | ✅ Kuat | 8 domain, dedup rapi, tiap domain punya ≥2 kelas sinyal (Hal. 7). |
| ADS_REDIRECT | ✅ Kuat | Rantai redirect terdokumentasi, ≤5 hop, status per hop (Hal. 10). |
| ADS_STORE | ✅ Kuat | APK langsung GCS, ukuran byte tercatat (Hal. 10). |

---

## 2. Klaim LEMAH / perlu perhatian

### ⚠️ ADS_AUDIT (Hal. 10) — **paling berisiko**
Klaim: "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored."
- GA/GTM: ada (G-2ETJW8HYGE, GTM-P5T9KBTL). ✅
- Affiliate (heylink): ada. ✅
- **Pixel: KOSONG** — baris "AdSense: | Pixel:" kosong di dossier.
- **Sponsored: tidak disebut eksplisit** di mana pun.
- **Anomali tracker:** muncul `G-1771851578` dan `G-FISHING` yang **tidak dijelaskan** asalnya (apakah milik seed atau domain klaster?). Ini bisa dipertanyakan auditor.
- **Rekomendasi:** jika aturan mensyaratkan "lengkap" = GA+GTM+Pixel+affiliate+sponsored, klaim ini **tidak terpenuhi penuh**. Pertimbangkan turunkan ke klaim yang lebih sempit, atau tambahkan bukti Pixel/sponsored.

### ⚠️ LEGAL_CLAIM (Hal. 10) — **lemah**
Klaim: "Klaim lisensi, ToS, badge 18+, kontak resmi didokumentasikan."
- Yang ada hanya **satu kalimat marketing**: "situs game online terpercaya… sudah berjalan sejak 2015."
- **Tidak ada bukti eksplisit** untuk: lisensi (PAGCOR/MGA/dll), ToS, badge 18+, kontak resmi.
- **Rekomendasi:** jika aturan butuh ≥2 dari 4 elemen, klaim ini rapuh. Cek apakah halaman footer punya badge 18+/ToS yang belum dikutip — kalau ada, tambahkan kutipan verbatim.

### ⚠️ EVID_KEYWORD (Hal. 6) — **catatan kecil**
- Kata kunci "togel" dan "casino" muncul, tapi **"pasaran"** (disebut di tabel klaim) **tidak muncul** di kutipan verbatim. Pastikan "pasaran" benar-benar ada di halaman, atau hapus dari dasar klaim.

### ⚠️ [SEC:PAY] — **kosong**
- Halaman deposit **tidak menampilkan metode pembayaran apa pun** ("Teks hanya menampilkan judul 'Cara Pembayaran'").
- Ini **tidak merusak klaim** (tidak ada item_code PAY), tapi melemahkan narasi "QRIS, DANA, OVO, GOPAY, LINKAJA, BCA/BRI/BNI/Mandiri" yang diklaim di Ringkasan. **Kontradiksi internal**: ringkasan menyebut metode pembayaran, tapi SEC:PAY bilang tidak ada rincian. Auditor bisa menandai ini.

---

## 3. Sinyal klaster — evaluasi independensi

Klaim KLASTER_3 menyebut "≥2 kelas sinyal independen". Perhatikan:
- **NS Cloudflare gigi/watson** — dipakai oleh **7 dari 8 domain**. Ini sinyal yang **sangat umum** (Cloudflare shared NS), bukan bukti kuat keterkaitan.
- **Favicon hash 2b8ad2d33455** — dipakai semua domain. Ini sinyal **kuat** (unik).
- **GA/GTM ID** — dipakai semua. **Kuat**.
- **rel=canonical ke spaceman88.com** — hanya di seed. **Kuat untuk seed**, tapi tidak membuktikan domain lain.
- **heylink redirect** — bukti keterkaitan **paling kuat** karena rantai redirect terdokumentasi per domain.

**Penilaian:** klaster **cukup kuat** karena favicon + GA/GTM + heylink redirect adalah 3 kelas independen yang solid. NS Cloudflare sebaiknya **tidak dihitung** sebagai sinyal utama (terlalu generik). Pastikan dossier tidak mengandalkan NS sebagai pembeda.

**Catatan khusus `relay.caltech.it.com`:** status **HTTP 403** dan hanya "Portal LiveChat /login". Ini domain paling lemah di klaster — pastikan tetap punya ≥2 sinyal valid (favicon + GA/GTM + dirujuk DOM mabcafe.com). Jika auditor ketat soal "domain aktif", 403 bisa jadi celah.

---

## 4. Potensi pelanggaran aturan

### ✅ Data pribadi — AMAN
- Kontak `eralsadewa85@gmail.com` adalah **email ketua tim**, bukan korban. ✅
- **Tidak ada NIK/HP korban** di dossier. ✅
- Pernyataan integritas sudah menyebut ini eksplisit. ✅

### ⚠️ Penggunaan AI — perlu dicek
- Model: `deepseek/deepseek-v4.1-flash:uncensored`. Pastikan ini **model wajib** sesuai aturan hackathon (dossier menyebut "Model wajib"). Jika bukan model yang diwajibkan, bisa jadi temuan.
- Dossier menyatakan "seluruh klaim diverifikasi manual" — **bagus**,
