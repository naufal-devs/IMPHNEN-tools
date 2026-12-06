# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T05:37:24+07:00 WIB

# Pra-Audit Review — SUB-000026 (MEKARA)

Ringkas: klaim inti (EVID_*, LINK_ALT, KLASTER_*) punya dukungan tekstual yang cukup kuat di dossier. Namun ada **beberapa klaim yang buktinya tipis atau tidak ada di teks**, plus **satu potensi pelanggaran aturan** (data pribadi). Detail per item di bawah.

---

## 1. Klaim yang buktinya LEMAH / TIDAK ADA di teks dossier

| item_code | Status | Catatan |
|---|---|---|
| **ADS_REDIRECT** | ⚠️ Sebagian | Rantai redirect yang terdokumentasi adalah `sipendek.com/daftartaro/ → tarojago.com → taromewah` (3 hop). Ini **rantai link alternatif/mirror**, bukan jelas "rantai redirect iklan". Dossier tidak menyebut iklan/ad network apa pun yang mengantar ke mirror. Pastikan definisi item "iklan" memang mencakup redirect mirror ini, atau tandai sebagai klaim lemah. |
| **ADS_AUDIT** | ⚠️ Sebagian | GA/GTM/Pixel **ada** (G-X26HYP4083, GTM-MF9VVZX, Pixel 165971065669324). Tapi **AdSense kosong** ("AdSense: |") dan **affiliate/sponsored** hanya diisi ulang dengan GA/GTM/Pixel + shortlink sipendek — tidak ada bukti pelacak afiliasi/postback sungguhan. Jika item mensyaratkan "lengkap" (GA/GTM/Pixel/**affiliate**/**sponsored**), ini berisiko ditolak. |
| **ADS_STORE** | ⚠️ Perlu klarifikasi | Yang ada hanya **APK** (`apk-00.com/apk/tarotogel.apk`, 2.304.908 byte). **Tidak ada Play Store listing**. Jika item menerima "APK **atau** Play Store", aman; jika butuh keduanya, kurang. |
| **EVID_KEYWORD** | ⚠️ Perlu cek | Kata kunci terdeteksi: togel, toto 4d, pasaran, login, daftar, promo. **"RTP" dan "deposit/WD" dan "bonus"** disebut di dasar klaim tabel, tapi **tidak muncul eksplisit** di kutipan verbatim maupun daftar kata kunci. Hanya "PROMO LOGIN DAFTAR" yang verbatim. Verifikasi apakah RTP/deposit/WD/bonus benar-benar ada di halaman (Hal. 4). |

---

## 2. Sinyal klaster — periksa independensi

Klaim **KLASTER_SIG2** dan **KLASTER_3** mensyaratkan sinyal dari **kelas independen**. Di tabel klaster, **semua 6 domain diberi 4 kelas sinyal yang identik** (tracker, cloaking template, tautan/rantai redirect, distribusi APK/judul). Ini menimbulkan dua kekhawatiran:

- **Tracker (GA/GTM/Pixel) sebagai satu kelas** — wajar, tapi pastikan tidak dihitung ganda sebagai "GA" + "GTM" + "Pixel" menjadi 3 kelas. Di dossier ketiganya digabung jadi satu kelas `tracker_...`, jadi ini **sudah benar** (bagus).
- **"cloaking_template_shopify_dan_cloudinary"** — apakah template Shopify dan aset Cloudinary dianggap **satu** kelas atau dua? Jika dua, hati-hati over-counting. Dossier menyatukannya jadi satu string, jadi konsisten.
- **Risiko klaster tunggal:** `2gunsfancybailbonds.com` dan `ffsynthesis.net` hanya terhubung lewat **tracker + template identik**, bukan lewat rantai redirect/tautan DOM. Judulnya beda (RAJABANDOT, STK88). Ini sinyal nyata tapi **lebih lemah** dari 4 domain TARO* yang terhubung via rantai 301/302 aktual. Untuk KLASTER_3 (≥3 domain dengan ≥2 kelas), 4 domain TARO* sudah cukup — jadi aman. Tapi jangan mengandalkan 2guns/ffsynthesis sebagai penopang utama.

**Kesimpulan klaster:** KLASTER_SIG2 dan KLASTER_3 **didukung** oleh 4 domain TARO* (thejuicekit, taromaju, sipendek, tarojago, taromewah) yang punya rantai redirect + tracker + judul identik. Klaim sah.

---

## 3. Potensi pelanggaran aturan — DATA PRIBADI

⚠️ **Temuan penting:** Dossier menyatakan *"Tidak ada data pribadi korban (NIK/HP/kredensial bocor)"*. Secara isi dossier **benar** — tidak ada NIK/HP mentah yang tercetak.

**Namun** field `contact` di claims.json berisi **`eralsadewa85@gmail.com`** — ini email ketua tim, bukan korban, jadi **bukan pelanggaran**. Aman.

Yang perlu diwaspadai: pastikan di **halaman bukti (Hal. 3–8)** tidak ada screenshot yang menampilkan NIK/HP pelanggan (mis. di form deposit). Dossier teks bersih, tapi screenshot belum bisa saya lihat — **minta peserta memverifikasi visual**.

---

## 4. Inkonsistensi kecil yang perlu dirapikan

1. **`[SEC:PAY]` kosong** — "Belum ada data instrumen pembayaran". Padahal di klaster `joiatb00ep.taromewah.com` disebut menampilkan **QRIS/OVO/GOPAY/BCA/BRI/BNI/Mandiri**. Ini kontradiksi: bukti pembayaran ada di teks klaster tapi section PAY menyatakan kosong. **Rapikan** — bisa jadi bukti tambahan yang menguatkan kategori judol.
2. **`Redirect Hops Home: [{"url": "https://thejuicekit.com/", "status": 200}]`** — hanya 1 hop, tidak ada redirect. Wajar (seed langsung 200), tapi pastikan tidak diklaim sebagai "rantai redirect" di ADS_REDIRECT.
3. **`crt.sh:` kosong** di section CLUSTER — field disebut di metode tapi tidak diisi. Bukan pelanggaran, tapi bukti TLS SAN hanya `*.thejuicekit.com` (tidak membantu klaster). Tidak masalah karena klaster ditopang sinyal lain.
4. **`AdSense: |`** kosong — konsisten dengan ADS_AUDIT yang lemah (lihat poin 1).

---

## 5. Ringkasan verdict pra-audit (bukan skor final)

| Kategori | Item | Verdict |
|---|---|---|
| ✅ Didukung kuat | EVID_BASIC, EVID_ACT
