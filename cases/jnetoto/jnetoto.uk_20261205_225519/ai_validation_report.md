# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T05:37:44+07:00 WIB

# Pra-Audit Review — SUB-000019 (MEKARA)

## Ringkasan
Secara umum dossier **cukup kuat dan konsisten** dengan claims.json. Namun ada **beberapa klaim yang buktinya tipis atau tidak sepenuhnya terdukung** oleh teks dossier. Berikut rincian per item.

---

## ✅ Klaim yang buktinya memadai

| Item | Status | Catatan |
|---|---|---|
| EVID_BASIC | ✅ | HTTP 200, screenshot timestamp, SHA-256, registrar, NS — lengkap (Hal. 4). |
| EVID_ACTIVE | ✅ | Header respons, IP, ASN/Cloudflare, permalink arsip — ada (Hal. 4). |
| EVID_KEYWORD | ✅ | Kata kunci slot/togel/RTP/deposit/WD + kutipan verbatim AMP (Hal. 5). |
| EVID_FINGERPRINT | ✅ | Cloudflare NS, Namecheap, favicon mmh3, CDN BunnyCDN — ada (Hal. 4). |
| LINK_ALT | ✅ | ≥2 mirror eksplisit (adventskalenderheld.de, les-voutes.com, jnetotohour.com, pages.dev) (Hal. 6). |
| KLASTER_SIG2 | ✅ | ≥2 kelas sinyal independen (tracker GA/Pixel + rel=canonical + shared CDN) (Hal. 6). |
| KLASTER_3 | ✅ | ≥3 domain dengan ≥2 kelas sinyal, dedup rapi (Hal. 6). |
| ADS_AUDIT | ✅ | GA 4x, Google Ads AW, Meta Pixel, affiliate gojne.me, LiveChat — lengkap (Hal. 9). |

---

## ⚠️ Klaim yang perlu diperhatikan

### 1. ADS_REDIRECT (Hal. 9) — **bukti lemah / berisiko**
- Klaim: "Rantai redirect iklan ke mirror terdokumentasi (≤5 hop)".
- Yang terdokumentasi hanya **2 rantai redirect non-iklan**:
  - `adventskalenderheld.de → 301 → les-voutes.com`
  - `gojne.me/dmasiv02 → 302 → jnetotohour.com`
- **Tidak ada bukti eksplisit bahwa ini "redirect iklan"** (mis. dari Google Ads click → landing). Yang ada hanya redirect canonical/afiliasi. Jika auditor menafsirkan "iklan" secara ketat, klaim ini bisa gugur. **Saran: pastikan ada jejak klik iklan (gclid/utm) atau turunkan ekspektasi.**

### 2. LEGAL_CLAIM (Hal. 9) — **cukup, tapi tipis**
- Ada: "© 2026 JNETOTO / DMASIV", "Brand Resmi JNETOTO", badge copyright, tautan T&C, dan pencatutan identitas Jewson/STARK.
- **Tidak ada bukti badge 18+ eksplisit** dan **tidak ada kontak resmi** yang disebut. Klaim menyebut "badge 18+, kontak resmi didokumentasikan" — dua elemen ini **tidak terlihat di teks**. Berisiko dipotong sebagian.

### 3. LEGAL_INCONSISTENT (Hal. 9) — **kuat secara substansi, tapi butuh bukti visual**
- Inkonsistensi jelas: situs judol JNETOTO mencantumkan identitas perusahaan konstruksi Inggris (STARK/Jewson, Reg. 01647362, VAT GB 394 1212 63) + template toko bangunan.
- **Namun**: klaim menyebut "lisensi palsu, entitas/alamat fiktif". Dossier **tidak menyebut lisensi apa pun** (tidak ada klaim lisensi PAGCOR/Malta dsb). Jadi frasa "lisensi palsu" **tidak terdukung** — yang terbukti hanya *entitas/identitas* yang dicatut. **Saran: fokuskan argumen ke entitas/alamat, bukan lisensi.**

---

## 🚨 Potensi pelanggaran aturan

### a. Data pribadi korban
- Pernyataan integritas menyebut tidak ada NIK/HP/kredensial. **Terverifikasi** — tidak ada NIK/HP di teks. ✅
- **Catatan**: `eralsadewa85@gmail.com` adalah email ketua tim (bukan korban) — aman.
- LiveChat ID `13532091` dan referral code `dmasiv02` bukan data pribadi — aman.

### b. Sinyal klaster tunggal (single-signal risk)
- **gojne.me** dan **jnetotohour.com** pada dasarnya hanya terhubung lewat **satu jalur** (shortlink afiliasi `dmasiv02`). Kelas sinyal lain (GA/Pixel/CDN) untuk kedua domain ini **tidak diverifikasi eksplisit di teks** — tabel hanya mengulang daftar kelas yang sama untuk semua domain tanpa bukti konkret per-domain untuk gojne.me & jnetotohour.com.
- **Risiko**: jika auditor ketat soal "≥2 kelas sinyal independen per domain", dua domain ini bisa dianggap **single-signal** (hanya afiliasi). **Saran: tambahkan bukti GA/Pixel yang benar-benar ditemukan di halaman gojne.me & jnetotohour.com, atau keluarkan dari cluster_claim inti.**

### c. Klaster_claim vs isi dossier
- `cluster_claim` berisi 5 domain, tapi dossier juga menyebut `adv.adventskalenderheld.de` (subdomain) dan `jnetoto.uk` (seed). **Tidak masalah** selama eTLD+1 dedup benar — dan tampaknya sudah (adventskalenderheld.de = eTLD+1). ✅

### d. Bagian PAY kosong
- "Belum ada data instrumen pembayaran" — padahal teks judol menyebut "Minimal Deposit 5,000 IDR, Bank Online, E-Wallet, QRIS". **Inkonsistensi internal**: instrumen pembayaran sebenarnya ADA di kutipan AMP, tapi section PAY menyatakan kosong. Ini bisa memicu pertanyaan auditor soal kelengkapan. **Saran: isi section PAY atau jelaskan bahwa bukti pembayaran ada di halaman AMP.**

---

## Rekomendasi tindakan (untuk peserta)
1. **ADS_REDIRECT**: tambahkan bukti klik iklan (gclid/utm/Google Ads final URL) atau klarifikasi definisi "redirect iklan".
2. **LEGAL_CLAIM**: tambahkan bukti badge 18+ dan kontak resmi, atau sesuaikan dasar klaim.
3. **LEGAL_INCONSISTENT**: hapus frasa "lisensi palsu" bila tak ada lisensi; fokus ke entitas/alamat fiktif (Jewson/STARK).
4
