# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T08:46:52+07:00 WIB

# Review Pra-Audit — SUB-000170 (MEKARA)

## 1. Verifikasi item_code → bukti dossier

| item_code | Hal. | Bukti ditemukan? | Catatan |
|---|---|---|---|
| EVID_BASIC | 3 | ✅ | HTTP 200, SHA-256 body, screenshot ber-timestamp, judul halaman. Kuat. |
| EVID_ACTIVE | 3 | ✅ | Header respons lengkap (CF-RAY, server, cookie), NS darl/rosa, registrar NameCheap. Kuat. |
| EVID_KEYWORD | 4 | ✅ | Daftar kata kunci + kutipan verbatim (slot, togel, RTP, deposit/WD, pasaran TOTO). Kuat. |
| EVID_FINGERPRINT | 3 | ⚠️ | Favicon mmh3, NS, registrar ada — tapi **"framework/tema/vendor"** yang dijanjikan di tabel klaim tidak eksplisit disebut. Vendor game (Pragmatic, PG Soft, dll.) ada di Hal. 4, bukan Hal. 3. **Rujukan halaman perlu dikoreksi** atau tambahkan bukti framework. |
| LINK_ALT | 5 | ✅ | ≥2 mirror terdaftar (login2, gacoan88.com, mobileee, pages.dev). Kuat. |
| KLASTER_SIG2 | 5 | ✅ | ≥2 kelas independen: DNS/NS, Meta Pixel identik, Tawk.to ID, redirect 302. Kuat. |
| KLASTER_3 | 5 | ✅ | 7 domain, ≥2 kelas sinyal, dedup rapi. Kuat. |
| ADS_AUDIT | 7 | ⚠️ | Meta Pixel (5), TikTok Pixel, Tawk.to, redirect tercatat. **GA/GTM kosong** ("GA: | GTM:") dan **AdSense kosong**. Klaim "audit pelacak lengkap" agak overclaim — tulis eksplisit "tidak ditemukan GA/GTM/AdSense" agar tidak dianggap kelalaian. |
| LEGAL_CLAIM | 7 | ⚠️ | Hanya "GLI tanpa badan hukum". **Badge 18+, ToS, kontak resmi tidak didokumentasikan** padahal diminta di tabel klaim. Perlu ditambah atau turunkan klaim. |
| LEGAL_INCONSISTENT | 7 | ⚠️ | Hanya menyebut "GLI tanpa badan hukum/nomor izin". **Tidak ada bukti entitas/alamat fiktif atau lisensi palsu yang eksplisit** (mis. kutipan "licensed by X" yang tak terverifikasi). Klaim SEMI 3 poin ini paling lemah — perlu kutipan verbatim klaim lisensi dari halaman. |

## 2. Sinyal klaster — cek independensi

Klaim "≥2 kelas independen" **valid**, namun perlu diwaspadai:

- **Meta Pixel + TikTok Pixel + Tawk.to** semuanya adalah *embed pihak ketiga* — secara teknis independen dari DNS, tapi jika satu template situs dipakai ulang, ketiganya bisa muncul bersamaan. Sudah dimitigasi dengan adanya **NS kembar + redirect 302 + canonical/amphtml** sebagai kelas berbeda. **Aman.**
- ⚠️ **Anomali NS yang perlu dijelaskan:** dossier menyebut "NS kembar darl/rosa" sebagai sinyal, tetapi di tabel klaster:
  - `gacoan88.com` → NS **kim/todd**
  - `24jamaktif.com` → NS **newt/pam**
  - `gacoan88mantap.com` → NS **registrar-servers.com**
  
  Jadi hanya sebagian domain berbagi darl/rosa. **Jangan klaim "semua berbagi NS kembar"** — tulis "sebagian". Ini titik yang paling mungkin ditanya auditor.

## 3. Potensi pelanggaran aturan

- ✅ **Tidak ada NIK/HP mentah korban.** Bagian pembayaran (Hal. 5) secara eksplisit menyatakan "tidak ada nomor rekening/nama pemilik" — bagus, konsisten dengan Pernyataan Integritas.
- ✅ Tidak ada kredensial bocor.
- ⚠️ **Email ketua** (`eralsadewa85@gmail.com`) muncul di dossier — ini data kontak peserta, bukan korban, jadi wajar. Pastikan memang boleh dipublikasikan.
- ⚠️ **Konsistensi timestamp:** `found_at` = 2026-12-05T23:33:57+07:00, header HTTP `Date: Sat, 05 Dec 2026 16:34:09 GMT` = 23:34:09 WIB. Selisih 12 detik — **wajar** (request vs capture). Aman.

## 4. Ringkasan tindakan yang disarankan (sebelum submit)

1. **EVID_FINGERPRINT** — pindahkan rujukan ke Hal. 4 (vendor game) atau tambahkan bukti framework/tema di Hal. 3.
2. **ADS_AUDIT** — tulis eksplisit "GA/GTM/AdSense: tidak ditemukan" agar tidak dianggap kosong/terlewat.
3. **LEGAL_CLAIM** — tambahkan bukti badge 18+, ToS, dan kontak resmi; jika tidak ada, turunkan klaim.
4. **LEGAL_INCONSISTENT** — sertakan **kutipan verbatim** klaim lisensi/entitas dari halaman untuk memperkuat status "inkonsisten".
5. **Klaster** — perjelas bahwa NS kembar darl/rosa hanya berlaku pada subset domain (seed, mobileee, login2), bukan seluruh 7 domain.

**Catatan:** Ini bukan skor final. Keputusan penilaian tetap di tangan peserta/juri.
