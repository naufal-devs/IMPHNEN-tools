# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T08:41:32+07:00 WIB

# Review Pra-Audit — SUB-000056 (Tim MEKARA)

## 1. Verifikasi Klaim vs Bukti Dossier

| item_code | Hal. | Bukti ditemukan? | Catatan |
|---|---|---|---|
| EVID_BASIC | 4 | ✅ | HTTP 200, screenshot timestamp, SHA-256 body, NS Cloudflare — lengkap |
| EVID_ACTIVE | 4 | ✅ | Header respons, IP (104.21.86.191 / 172.67.136.27), ASN Cloudflare, CF-RAY. **Tapi permalink arsip tidak terlihat** — klaim menyebut "permalink arsip", dossier hanya menyebut screenshot. Perlu dicek apakah arsip (web.archive.org) benar ada. |
| EVID_KEYWORD | 5 | ✅ | Kata kunci + kutipan verbatim + RTP/pasaran/deposit-WD — kuat |
| EVID_FINGERPRINT | 4 | ⚠️ | Favicon mmh3, NS, registrar ada. Namun "framework, tema/vendor, hosting, CDN" — **framework/tema/vendor tidak eksplisit disebut** di Hal. 4. Hanya hosting/CDN (Cloudflare) & registrar. Klaim bisa lemah bila auditor menuntut framework. |
| LINK_ALT | 6 | ✅ | ≥2 mirror terdaftar (6 mirror) — kuat |
| KLASTER_SIG2 | 6 | ✅ | ≥2 kelas sinyal (NS kembar, pixel, APK, tautan eksplisit) — kuat |
| KLASTER_3 | 6 | ✅ | 6 anggota non-seed, dedup eTLD+1 rapi — kuat |
| ADS_AUDIT | 9 | ⚠️ | Meta Pixel & Kwai Pixel ada. **GA/GTM kosong** ("GA: | GTM:"). Klaim "audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored" — GA/GTM tidak terisi. Bisa dipersoalkan sebagai tidak lengkap. |
| ADS_STORE | 9 | ✅ | Dua APK (CloudFront & S3) dengan ukuran byte — kuat. **Tapi tidak ada Play Store listing**; klaim menyebut "APK **atau** Play Store" jadi masih valid. |
| LEGAL_CLAIM | 9 | ✅ | Badge 18+, GLI, copyright — terdokumentasi |
| LEGAL_INCONSISTENT | 9 | ⚠️ | Hanya "Copyright tanpa badan hukum maupun nomor izin". **Tidak ada bukti entitas/alamat fiktif atau lisensi palsu yang eksplisit** (mis. nomor izin yang diklaim tapi tidak valid). Ini klaim SEMI 3 poin — perlu bukti inkonsistensi konkret, bukan sekadar "tidak ada izin". |

## 2. Sinyal Klaster Tunggal (Risiko)

Beberapa anggota klaster **hanya bersandar pada satu kelas sinyal yang sama** (NS kembar Cloudflare). Perhatikan:

- **`bingurl.org`** — NS-nya `arvind/eloise.ns.cloudflare.com`, **berbeda** dari klaster arely/sullivan & skip/zoe. Bukti konkretnya hanya "shortlink /grab4d" + pixel tertanam. Ini **titik terlemah** klaster: tidak berbagi NS kembar, tidak berbagi APK. Pastikan ada ≥2 kelas independen yang benar-benar terdokumentasi (tautan eksplisit + pixel) — saat ini terlihat hanya tautan + pixel, tanpa NS/APK. Cek apakah cukup untuk KLASTER_3.
- **`grablivepools.asia`** — NS `cosmos/nova.dns-parking.com` (bukan Cloudflare kembar). Bukti: "situs livedraw terafiliasi yang tertaut langsung dari grab4d-official.cam". **Hanya 1 kelas sinyal (tautan)**. Ini juga lemah untuk dimasukkan sebagai anggota klaster ber-≥2 kelas sinyal.
- **`assetsimg.store`** — hanya berbagi NS kembar skip/zoe + aset gambar. Tidak ada pixel/APK/tautan eksplisit ke GRAB4D selain path `/uploads/grab4d/`. Cukup tapi tipis.

**Rekomendasi:** untuk `bingurl.org` dan `grablivepools.asia`, tambahkan bukti kelas kedua (mis. pixel yang sama terverifikasi di halaman mereka, atau NS/registrar yang sama) atau turunkan dari klaim klaster inti agar KLASTER_3 tidak digugurkan.

## 3. Potensi Pelanggaran Aturan

- **Data pribadi korban:** ✅ Tidak ada NIK/HP mentah. Kontak ketua (`eralsadewa85@gmail.com`) adalah email tim, bukan korban — aman. Pernyataan integritas sudah menegaskan hal ini.
- **Modifikasi DOM:** Diklaim tanpa edit DOM — konsisten dengan metode pasif.
- **Konsistensi waktu:** `found_at` 2026-12-05T23:21:40+07:00 = 16:21:40 GMT, cocok dengan header `Date: Sat, 05 Dec 2026 16:21:45 GMT`. ✅ Konsisten.
- **Milestone ACT_*:** Dossier menyebut "Total Klaim 22 dengan aturan milestone ACT_*" dan "Cap klaster 20/20", tetapi **rincian item ACT_* tidak muncul** di excerpt. Pastikan item ACT_* benar-benar ada di halaman yang diklaim, karena total 22 tidak bisa direkonsiliasi dari 11 item yang terlihat (11 item ≠ 22 poin).

## 4. Ringkasan Prioritas Perbaikan

1. **Tinggi:** Perkuat `bingurl.org` & `grablivepools.asia` dengan kelas sinyal kedua, atau keluarkan dari klaster inti.
2. **Tinggi:** Lengkapi `ADS_AUDIT` — isi GA/GTM atau ubah dasar klaim agar tidak menyebut "lengkap".
3. **Sedang:** `EVID_FINGERPRINT` — sebutkan framework/tema/vendor secara eksplisit di Hal. 4.
4. **Sedang:** `LEGAL_INCONSISTENT` — tambahkan bukti inkonsistensi konkret (mis. nomor izin yang diklaim vs tidak valid), bukan hanya "tidak ada izin".
5. **Rendah:** `EVID_ACTIVE` — pastikan permalink arsip benar-benar ada, bukan hanya screenshot.
6. **Rendah:** Rekonsiliasi 11 item vs "22 poin" — pastikan item ACT_* terdokumentasi.

**Catatan:** Ini bukan skor final. Keputusan akhir tetap di tangan peserta/tim.
