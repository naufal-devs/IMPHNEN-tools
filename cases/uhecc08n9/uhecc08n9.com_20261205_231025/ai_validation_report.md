# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T10:01:38+07:00 WIB

# Pra-Audit Review — SUB-000043 (MEKARA)

## Ringkasan
Secara umum dossier **cukup kuat** untuk klaim klaster (tenantId 5454772 + favicon mmh3 + ikon app identik + rantai 302) — ini sinyal yang benar-benar independen dan saling menguatkan. Namun ada **beberapa klaim yang buktinya tipis atau tidak ada di teks**, dan **satu potensi pelanggaran aturan** yang perlu diperhatikan.

---

## ⚠️ Potensi Pelanggaran Aturan (prioritas)

**1. `LEGAL_INCONSISTENT` — klaim "inkonsistensi terbukti" tidak didukung bukti eksplisit.**
Di halaman 10 hanya ada kutipan klaim legal (BW888 N.V., Curaçao, lisensi GLH-OCCHKTW0666862023). **Tidak ada satu pun kalimat yang menyatakan inkonsistensinya** (mis. "lisensi tidak ditemukan di daftar regulator Curaçao", "alamat fiktif", "entitas berbeda dengan registrar", dsb). Klaim ini berkelas SEMI (3 poin) — tanpa bukti eksplisit, reviewer bisa menolaknya. **Saran:** tambahkan 1–2 baris bukti konkret (mis. cek nomor lisensi di situs GCB Curaçao, atau tunjukkan kontradiksi entitas/alamat).

**2. Data pribadi korban — aman.**
Pernyataan integritas menyebut tidak ada NIK/HP/kredensial. Yang muncul hanya email ketua tim (`eralsadewa85@gmail.com`) — itu **kontak peserta, bukan data korban**, jadi tidak melanggar. ✅ Tidak ada masalah di sini.

---

## 🔴 Klaim Lemah / Bukti Tidak Ditemukan di Teks

**3. `ADS_AUDIT` — kontradiktif dengan isi dossier.**
Klaim berbunyi "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored", tetapi teks di halaman 10 justru menyatakan: *"Google Analytics (GA4/UA), Google Tag Manager, Meta Pixel, dan Google AdSense **tidak ditemukan** pada DOM SPA."* Ini **bukan** audit lengkap — ini audit yang menyimpulkan ketiadaan. Secara aturan bisa jadi masih sah (audit = memeriksa dan melaporkan hasil), tapi **framing klaim menyesatkan**. **Saran:** pastikan definisi `ADS_AUDIT` di rubric mengizinkan "audit yang menyimpulkan tidak ada pelacak", atau turunkan ekspektasi.

**4. `ADS_REDIRECT` — bukti redirect ada, tapi bukan "redirect iklan".**
Rantai 302 yang terdokumentasi (bw888xc9 → seed, bw888 → ektwx5vb, dst.) adalah **redirect rotator/mirror**, bukan redirect iklan (ad → landing). Jika rubric `ADS_REDIRECT` mensyaratkan "rantai redirect **iklan**", ini lemah. Jika yang dimaksud "redirect ke mirror", maka sah. **Saran:** perjelas di narasi bahwa ini redirect rotator, bukan ad-click redirect.

**5. `EVID_FINGERPRINT` — sebagian bukti ada, sebagian kosong.**
Yang ada: favicon mmh3, tenantId, ikon app, registrar, Cloudflare (hosting/CDN). Yang **tidak ada**: framework/tema/vendor eksplisit (hanya tersirat dari `window.__APP_CONFIG__` dan aset `index-r2-*.js`). Cukup untuk lolos, tapi tipis.

**6. `EVID_KEYWORD` — kata kunci ada, tapi "RTP" dan "pasaran" tidak muncul verbatim.**
Daftar kata kunci terdeteksi: bw888, slot, casino, deposit, penarikan, bonus, pg, pp, jili. **"RTP" dan "pasaran" tidak ada di kutipan verbatim** meski disebut di dasar klaim. **Saran:** tambahkan kutipan yang memuat RTP/pasaran, atau hapus dari dasar klaim agar konsisten.

**7. `LINK_ALT` — mirror ada (≥2), tapi tidak ada "halaman link alternatif" eksplisit.**
Dossier menampilkan daftar mirror dan screenshot, tapi tidak ada bukti halaman berisi menu "Link Alternatif" di situs. Jika rubric mensyaratkan halaman link-alt, ini lemah; jika cukup "≥2 mirror terverifikasi", sah.

---

## 🟡 Sinyal Klaster Tunggal / Overlap

**8. Klaster 10 domain — sinyal "independen" sebenarnya berkorelasi tinggi.**
Ketiga "kelas sinyal" yang diklaim (tenantId, favicon/ikon, rantai 302) semuanya berasal dari **satu sumber konfigurasi yang sama** (`window.__APP_CONFIG__` + aset statis). Ini bukan 3 kelas benar-benar independen — lebih tepat "1 kelas konfigurasi + 1 kelas jaringan (302) + 1 kelas aset statis". Untuk `KLASTER_SIG2` (≥2 kelas independen) masih lolos, tapi **jangan mengklaim 3 kelas independen penuh** — reviewer ketat bisa mempertanyakan. **Saran:** framing ulang sebagai "konfigurasi tenant + topologi redirect + aset statis" dan akui korelasinya.

**9. `KLASTER_10` — 10 domain terverifikasi?**
Daftar berisi 10 domain (seed + 9). Tapi bukti konkret per-domain bervariasi: beberapa hanya "302 → X" tanpa bukti HTTP 200 langsung di domain itu sendiri (mis. `bw888x11.com` hanya "302 → yg7nimkbch.com"). Untuk `KLASTER_10` (≥10 domain **terverifikasi**), pastikan tiap domain punya minimal status/response tercatat. Saat ini beberapa hanya punya "302" tanpa status code eksplisit.

---

## 🟢 Yang Sudah Kuat
- `EVID_BASIC`, `EVID_ACTIVE`: header, IP, ASN, SHA-256, timestamp — solid.
- `KLASTER_SIG2`, `KLASTER_3`: tenantId + favicon + 302 — cukup untuk lolos.
- `LEGAL_CLAIM`: kutipan verbatim lengkap (entitas, lisensi, 18+, in-app purchase) — solid.
- Integritas data pribadi: bersih.

---

## Rekomendasi Cepat (untuk peserta)
1. **Tambah bukti eksplisit inkonsistensi** untuk `LEGAL_INCONSISTENT` — ini paling rawan ditolak.
2. **Perbaiki framing `ADS_AUDIT`** — jangan klaim "lengkap" jika hasil
