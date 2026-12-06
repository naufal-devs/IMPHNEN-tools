# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T08:23:07+07:00 WIB

# Review Pra-Audit — SUB-000022 (Tim MEKARA)

## 1. Verifikasi item_code → bukti dossier

| item_code | Hal. | Bukti di dossier | Status |
|---|---|---|---|
| EVID_BASIC | 3 | HTTP 200, screenshot timestamp, SHA-256 body, header | ✅ Kuat |
| EVID_ACTIVE | 3 | Header lengkap, IP (104.21.12.111 / 172.67.152.59), CF-RAY, NS, registrar | ✅ Kuat |
| EVID_KEYWORD | 4 | Kata kunci + kutipan verbatim (deposit, WD, RTP/slot, parlay, sbobet, dll.) | ✅ Kuat |
| EVID_FINGERPRINT | 3 | Registrar NameCheap, NS Cloudflare, favicon mmh3 (kosong!), TLS SAN | ⚠️ Lihat catatan |
| LINK_ALT | 5 | 5 URL mirror (seed + 3 anggota klaster + /promo.html & /slider.html) | ✅ Kuat |
| KLASTER_SIG2 | 5 | ≥2 kelas: NS kembar, rel=canonical, LiveChat 5801731, chatinst sk, GA/GTM | ✅ Kuat |
| KLASTER_3 | 5 | 4 domain eTLD+1 unik, dedup rapi | ✅ Kuat |
| ADS_AUDIT | 7 | GA UA-107764440-39, GTM-WZNR3CF, LiveChat, chatinst | ⚠️ Lihat catatan |
| LEGAL_CLAIM | 7 | Klaim "izin asosiasi perjudian Asia", badge GLI/Nexus/Copyright | ✅ Ada |
| LEGAL_INCONSISTENT | 7 | Badge tanpa badan hukum/nomor izin; klaim "resmi" tanpa entitas | ⚠️ Lihat catatan |

## 2. Klaim lemah / perlu diperkuat

**a. EVID_FINGERPRINT (Hal. 3) — favicon mmh3 kosong.**
Baris "Favicon mmh3" tidak memiliki nilai hash. Ini adalah sinyal fingerprint yang paling mudah diverifikasi silang antar-domain; kosongkan berarti kehilangan satu bukti kelas independen. **Isi nilai mmh3** atau hapus klaim agar tidak dianggap klaim tanpa dasar.

**b. ADS_AUDIT (Hal. 7) — "Audit pelacak lengkap" tidak sepenuhnya lengkap.**
- AdSense dan Meta Pixel **kosong** (tidak ada ID). Klaim "GA/GTM/Pixel/affiliate/sponsored" tidak terpenuhi untuk Pixel.
- Tidak ada bukti **affiliate/postback** eksplisit (hanya LiveChat + chatinst yang lebih tepat dikategorikan chat/widget, bukan affiliate tracker).
- **Rekomendasi:** turunkan narasi menjadi "GA + GTM + LiveChat + chatinst terverifikasi; Pixel/affiliate tidak ditemukan" — atau tambahkan bukti bila ada.

**c. LEGAL_INCONSISTENT (Hal. 7) — kelas SEMI, bukti masih inferensial.**
Dossier menyebut badge GLI/Nexus/Copyright "tanpa badan hukum maupun nomor izin resmi", tetapi **tidak mengutip verbatim** teks badge/ToS/footer. Untuk kelas SEMI (3 poin), sebaiknya ada:
- kutipan verbatim klaim lisensi,
- screenshot footer/badge,
- (idealnya) hasil query registri GLI/Nexus yang menunjukkan ketiadaan entitas.
Tanpa itu, "inkonsistensi terbukti" masih berupa kesimpulan, bukan bukti.

**d. KLASTER_3 — konsistensi NS perlu diklarifikasi.**
Dossier menyebut:
- seed & bolasenja-pro: NS `desiree/jake`
- bolasenja.net: NS `april/karl`
- promobolasenja.com: NS `dayana/piotr`

Ini **tidak masalah** untuk klaster (sinyal NS kembar hanya berlaku seed↔pro), tetapi tabel "Kelas Sinyal Independen" menuliskan `ns_kembar_desiree_jake...` untuk **semua** domain — berpotensi dibaca sebagai klaim yang tidak akurat. **Perbaiki label per-domain** agar tidak dianggap inkonsisten oleh auditor.

## 3. Sinyal klaster tunggal (single-signal risk)

Klaster saat ini bersandar pada **satu set sinyal yang saling berkorelasi** (NS Cloudflare + registrar NameCheap + GA/GTM + LiveChat/chatinst). Secara teknis ini ≥2 kelas, tetapi:

- **NS Cloudflare + NameCheap** adalah kombinasi sangat umum → bukan pembeda kuat.
- **GA/GTM + LiveChat + chatinst** bisa jadi satu stack vendor yang sama (satu operator).
- **Sinyal yang benar-benar independen dan kuat:** `rel=canonical` eksplisit seed→pro, dan **origin pendaftaran bersama** `http://216.83.47.238/_View/Register.aspx` (disebut untuk promobolasenja.com).

**Rekomendasi:** angkat **IP origin 216.83.47.238** sebagai sinyal kelas tersendiri (hosting/origin), dan verifikasi apakah IP yang sama muncul di domain lain. Ini akan memperkuat KLASTER_SIG2/3 secara signifikan dan mengurangi ketergantungan pada sinyal Cloudflare generik.

## 4. Potensi pelanggaran aturan (data pribadi)

- ✅ **Tidak ada NIK/HP korban mentah** yang terlihat di dossier.
- ⚠️ **Email ketua** `eralsadewa85@gmail.com` muncul di header dossier — ini data kontak peserta, bukan korban, jadi **aman**.
- ⚠️ **IP origin `216.83.47.238`** dipublikasikan — ini IP server, bukan data pribadi, **aman**.
- ⚠️ **Catatan:** pastikan screenshot halaman deposit (jika ada form Bank Name/Account Name/Account Number) **tidak menampilkan** nama/nomor rekening member nyata. Dossier menyebut field tersebut ada, tetapi tidak ada screenshot form-nya di excerpt — **verifikasi manual** agar tidak ada data rekening korban yang terpampang.

## 5. Ringkasan tindakan sebelum submit

1. **Isi nilai favicon mmh3** (EVID_FINGERPRINT).
2. **Koreksi narasi ADS_AUDIT** — akui Pixel/affiliate tidak ditemukan, atau tambahkan bukti.
3. **Tambahkan kutipan verbatim** badge/ToS/footer untuk LEGAL_INCONSISTENT (kelas SEMI butuh bukti eksplisit).
4. **Perbaiki label NS per-domain** di tabel klaster (jangan seragamkan `desiree/jake`).
5. **Angkat IP origin 216
