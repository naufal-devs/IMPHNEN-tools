# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T08:04:07+07:00 WIB

# Review Pra-Audit — SUB-000009 (Tim MEKARA)

## 1. Verifikasi item_code → bukti dossier

| item_code | Hal. | Bukti ditemukan? | Catatan |
|---|---|---|---|
| EVID_BASIC | 3 | ✅ | HTTP 200, SHA-256 body, screenshot ber-timestamp, judul halaman. Kuat. |
| EVID_ACTIVE | 3 | ✅ | Header respons mentah, IP A, NS Cloudflare, registrar NameCheap, favicon mmh3. Kuat. |
| EVID_KEYWORD | 5 | ✅ | Kata kunci + kutipan verbatim + screenshot /promotion. Kuat. |
| EVID_FINGERPRINT | 3 | ✅ | Framework/tema tidak eksplisit disebut, tapi hosting/registrar/CDN/favicon ada. **Cukup**, meski "framework/tema/vendor" kurang tegas — pertimbangkan menambah jejak teknis (mis. generator meta, path aset). |
| KLASTER_SIG2 | 6 | ⚠️ | Lihat poin 2 di bawah. |
| ADS_AUDIT | 8 | ⚠️ | Lihat poin 3. |
| LEGAL_CLAIM | 8 | ✅ | Badge 18+, copyright tanpa badan hukum/izin. Cukup. |

## 2. Sinyal klaster — **risiko klaster tunggal / sinyal tidak independen**

Klaim `KLASTER_SIG2` mensyaratkan **≥2 sinyal dari ≥2 kelas independen**. Yang disajikan untuk `imbg.site`:

- `meta_pixel_...` (sama persis dengan seed)
- `registrar_kembar_namecheap`

**Masalah:** kedua sinyal ini **berbagi satu akar** — registrar NameCheap. Meta Pixel yang sama bisa dianggap sinyal independen (kelas pelacak), tetapi:
- NS `imbg.site` (anastasia/kurt) **berbeda** dari seed (ashley/bruce) → ini justru melemahkan "klaster" jika dipakai sebagai sinyal, tapi tidak dicantumkan sebagai kelas sinyal.
- Tidak ada bukti **konten/aset** yang eksplisit (mis. hash gambar, path aset) — hanya narasi "melayani logo & banner". **Lampirkan URL aset konkret** (mis. `https://imbg.site/.../logo.png`) + status 200 agar sinyal "host aset" berdiri sebagai kelas independen.

**Rekomendasi:** tambahkan minimal satu sinyal dari kelas berbeda yang **tidak** bersandar pada registrar — mis. (a) URL aset konkret + HTTP 200, (b) kesamaan favicon/hash, atau (c) kesamaan ID pelacak tambahan. Tanpa itu, `KLASTER_SIG2` berisiko dinilai **klaster tunggal berbasis registrar**.

## 3. ADS_AUDIT — **klaim lemah**

- GA/GTM/AdSense **kosong** (ditulis "GA: | GTM:"). Itu wajar, tetapi pastikan dossier menyatakan eksplisit "tidak ditemukan" agar tidak terbaca sebagai kelalaian.
- "Pelacak Afiliasi / Postback" hanya diisi ulang dengan dua Meta Pixel — **tidak ada bukti afiliasi/postback sebenarnya**. Jika tidak ada, tulis "tidak ditemukan" daripada menduplikasi pixel.
- Redirect hops hanya 1 hop (200) — tidak ada redirect/mirror yang terdokumentasi. Klaim "Redirect & Mirror" di judul bagian **tidak didukung isi**. Sesuaikan judul atau tambahkan bukti.

## 4. Potensi pelanggaran aturan — data pribadi

- ✅ **Tidak ada NIK/HP mentah** korban. Bagian pembayaran secara eksplisit menyatakan "nama pemilik rekening tidak tercantum". Bagus.
- ⚠️ **Cookie session terekspos di header mentah** (`XSRF-TOKEN`, `gengking-session`). Ini bukan data korban, tetapi **token sesi aktif** — pertimbangkan meredaksi nilai token di dossier final agar tidak dianggap membocorkan kredensial/sesi. Minimal beri catatan "token di-redaksi sebagian".
- ⚠️ Email ketua (`eralsadewa85@gmail.com`) tampil — wajar sebagai kontak tim, bukan data korban. Aman.

## 5. Inkonsistensi kecil yang perlu dirapikan

1. **Cap klaster "11/20"** — pastikan perhitungan milestone ACT_* konsisten dengan 7 item (AUTO 1+1+1+1 + AUTO 2+3+2 = 11). Angka 11 benar secara aritmetika, tetapi "Cap klaster 11/20" perlu dijelaskan basisnya agar auditor tidak bingung.
2. **`found_at` 2026-12-05** vs header `Date: Sat, 05 Dec 2026` — konsisten. ✅
3. **`crt.sh:`** di bagian klaster kosong setelah titik dua — isi atau hapus agar tidak terlihat seperti bukti yang gagal dimuat.
4. **TLS SAN** hanya `*.gading389.space` — tidak ada SAN untuk `imbg.site`; jika ingin memperkuat klaster, lampirkan SAN `imbg.site` terpisah.

## Ringkasan

- **Kuat:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, LEGAL_CLAIM.
- **Perlu diperkuat:** EVID_FINGERPRINT (tambah jejak framework/tema), **KLASTER_SIG2** (risiko sinyal tidak independen — tambah bukti aset konkret), **ADS_AUDIT** (GA/GTM/afiliasi kosong; judul "Redirect & Mirror" tak didukung).
- **Kepatuhan data:** tidak ada NIK/HP korban; **redaksi token sesi** di header mentah.

*Catatan: ini tinjauan pra-audit, bukan skor final. Keputusan akhir di tangan peserta.*
