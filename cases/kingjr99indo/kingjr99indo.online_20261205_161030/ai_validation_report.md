# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T00:28:56+07:00 WIB

# Pra-Audit Review — SUB-000003 (Tim MEKARA)

Berikut pemeriksaan per item_code terhadap bukti di dossier. Saya tidak memberi skor final; ini catatan untuk Anda tindak lanjuti.

## Ringkasan cepat
- **Bukti kuat & jelas:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, KLASTER_SIG2, KLASTER_3, ADS_REDIRECT, ADS_STORE.
- **Perlu perhatian / klaim lemah:** ADS_AUDIT (sebagian kosong), LEGAL_CLAIM (lemah, hanya narasi marketing).
- **Potensi pelanggaran aturan:** tidak ada NIK/HP korban mentah — aman. Tapi ada catatan soal `contact` (lihat bawah).

---

## Pemeriksaan per item

**EVID_BASIC (hal. 5)** — ✅ Didukung. HTTP 200, SHA-256 body, screenshot ber-timestamp, ringkasan. Lengkap.

**EVID_ACTIVE (hal. 5)** — ✅ Didukung. Header respons, IP (104.21.31.179 / 172.67.178.241), ASN/Cloudflare, NS, registrar, favicon mmh3. Catatan kecil: "permalink arsip" disebut di tabel klaim tapi tidak terlihat eksplisit di excerpt — pastikan ada di hal. 5 penuh.

**EVID_KEYWORD (hal. 6)** — ✅ Didukung. Daftar kata kunci (rtp, deposit, wd, maxwin, togel, dll.) + kutipan verbatim + screenshot halaman RTP. Kuat.

**EVID_FINGERPRINT (hal. 5)** — ✅ Didukung. Registrar (NameCheap), CDN (Cloudflare), favicon hash, TLS SAN. Framework/tema/vendor tidak eksplisit disebut — kalau item ini mensyaratkan "framework/tema/vendor", pastikan ada di hal. 5 penuh; kalau tidak, klaim bisa dianggap over-claim.

**LINK_ALT (hal. 7)** — ✅ Didukung. Halaman `/page/link-alternatif` + ≥2 mirror (kjraja.com, kjrwin.vip, kingjr99win.com). Memenuhi syarat ≥2.

**KLASTER_SIG2 (hal. 7)** — ✅ Didukung. ≥2 kelas sinyal independen (tracker_ga_pixel + link_alternatif_dan_apk) per domain. Terpenuhi.

**KLASTER_3 (hal. 7)** — ✅ Didukung. 4 domain eTLD+1 dengan ≥2 kelas sinyal, dedup rapi. Terpenuhi (bahkan melebihi).

**ADS_REDIRECT (hal. 9)** — ✅ Didukung. Rantai `kjraja.com -> 302 -> jxoaz12345.kjrwin.vip` = 1 hop, ≤5. Terpenuhi. Catatan: "Home" hanya 1 hop (200), rantai iklan terpisah — pastikan hop yang dihitung memang rantai iklan, bukan home.

**ADS_AUDIT (hal. 9)** — ⚠️ **Klaim lemah / berpotensi tidak lengkap.** Item ini mensyaratkan "GA/GTM/Pixel/affiliate/sponsored" lengkap. Di dossier:
- GA: G-BJ4W9JKRF3 ✅
- GTM: **kosong** (tidak ada ID)
- Pixel: 2 ID ✅
- AdSense: **kosong**
- Affiliate/sponsored: **tidak disebut sama sekali**

Jika aturan menuntut keempat kategori hadir, ini bisa gugur atau turun kelas. Minimal: tandai GTM/AdSense/affiliate sebagai "tidak ditemukan" secara eksplisit, jangan dibiarkan kosong tanpa keterangan.

**ADS_STORE (hal. 9)** — ✅ Didukung. APK `https://apk.spvbo.com/kingjr99.apk` teridentifikasi. (Tidak ada Play Store listing, tapi item berbunyi "APK **atau** Play Store" — terpenuhi via APK.)

**LEGAL_CLAIM (hal. 9)** — ⚠️ **Klaim lemah.** Yang didokumentasikan hanya narasi marketing ("situs judi online resmi terpercaya", "100% kerahasiaan", "WD terbayar lunas"). Item mensyaratkan "lisensi, ToS, badge 18+, kontak resmi". Dari excerpt:
- Lisensi: **tidak ada nomor/lembaga lisensi** — hanya klaim "resmi".
- ToS: **tidak terlihat**.
- Badge 18+: **tidak disebut**.
- Kontak resmi: **tidak terlihat** (hanya email ketua tim, bukan kontak situs).

Ini paling rawan. Kalau halaman penuh tidak memuat elemen-elemen itu, LEGAL_CLAIM sebaiknya diturunkan atau diberi catatan "klaim legal berbasis narasi, bukan dokumen".

---

## Catatan klaster & sinyal
- **Sinyal klaster tampak kuat, bukan klaster tunggal.** Empat domain berbagi GA + 2 Pixel + canonical + APK yang sama — ini multi-kelas independen, bukan satu sinyal diulang. Bagus.
- **Namun waspadai "sinyal turunan":** canonical ke kingjr99win.com dan APK yang sama bisa dianggap satu keluarga bukti. GA+Pixel adalah bukti paling independen; pastikan minimal satu kelas non-tracker (mis. redirect 302, DNS/RDAP) benar-benar terdokumentasi per domain, bukan hanya di seed.

## Potensi pelanggaran aturan
- **Data pribadi korban:** ✅ Aman. Tidak ada NIK/HP mentah. Yang ada hanya email ketua tim (`eralsadewa85@gmail.com`) — itu kontak peserta, bukan korban, jadi wajar.
- **Integritas:** pernyataan "tanpa modifikasi DOM" konsisten dengan metode pasif yang dideskripsikan. Tidak ada tanda pemalsuan tiket (memang belum ada tiket — disebut jujur di SEC:ACTION).
- **Konsistensi tanggal:** `found_at` 2026-12-06T00:26:38+07:00 vs header `Date: Sat, 05 Dec 2026 17:15:06 GMT` — konsisten (17:15 GMT = 00:15 WIB, selisih ~11 menit dari timestamp capture; masih wajar untuk pengambilan berurutan). Tidak masalah.

## Rekomendasi tindakan (untuk Anda putuskan)
1. **ADS_AUDIT:** lengkapi atau tandai eksplisit GTM/AdSense/affiliate yang kosong; kalau aturan menuntut lengkap, pertimbangkan turunkan.
2. **LEGAL_CLAIM:** cek hal. 9 penuh — kalau tidak ada lisensi
