# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T08:33:23+07:00 WIB

# Review Pra-Audit — SUB-000029 (Tim MEKARA)

## Ringkasan Verifikasi per item_code

| item_code | Bukti di dossier | Status |
|---|---|---|
| EVID_BASIC | Hal. 4: HTTP 200, SHA-256, screenshot timestamp, registrar | ✅ Kuat |
| EVID_ACTIVE | Hal. 4: header lengkap, IP, NS, CF-RAY | ✅ Kuat |
| EVID_KEYWORD | Hal. 5: judul, kata kunci, kutipan verbatim | ✅ Kuat |
| EVID_FINGERPRINT | Hal. 4: favicon mmh3, registrar, NS, CDN | ✅ Kuat |
| LINK_ALT | Hal. 6: ≥2 mirror (canonical, amphtml, hub) | ✅ Kuat |
| KLASTER_SIG2 | Hal. 6: NS kembar + LiveChat + chatinst sk | ✅ Kuat |
| KLASTER_3 | Hal. 6: 9 anggota, dedup eTLD+1 | ✅ Kuat |
| KLASTER_10 | Hal. 6: **hanya 9 anggota non-seed** | ⚠️ **Lihat catatan #1** |
| ADS_REDIRECT | Hal. 9: 3 rantai redirect ≤2 hop | ✅ Kuat |
| ADS_AUDIT | Hal. 9: LiveChat, chatinst, kode kampanye | ⚠️ **Lihat catatan #2** |
| LEGAL_CLAIM | Hal. 9: badge BMM/MGA, © | ✅ Cukup |
| LEGAL_INCONSISTENT | Hal. 9: badge tanpa badan hukum/nomor izin | ⚠️ **Lihat catatan #3** |

---

## Catatan Kritis

### 1. KLASTER_10 — klaim "10 domain" vs bukti 9 anggota
Dossier menyebut **"klaster 9 anggota non-seed (10 eTLD+1 unik bersama seed)"**. Secara aritmetika 9 + 1 seed = 10 eTLD+1 — **konsisten**. Namun tabel klaster di Hal. 6 hanya menampilkan **9 baris** (seed + 8 anggota), sementara `cluster_claim` berisi 9 domain non-seed. **Rekomendasi:** pastikan tabel Hal. 6 benar-benar memuat seluruh 9 anggota non-seed agar auditor tidak menghitung ulang dan menemukan selisih. Saat ini tabel tampak memuat 9 baris total (termasuk seed) — periksa apakah `devpromombl.pages.dev` dan `mblcuan77.click` keduanya terwakili sebagai baris tersendiri.

### 2. ADS_AUDIT — sinyal pelacak tipis
Kolom **GA/GTM/AdSense/Pixel kosong** ("GA: | GTM:"). Yang tersedia hanya LiveChat, chatinst, dan kode kampanye `mbl/mbl888`. Item ini berlabel **AUTO 3 poin** dengan deskripsi "GA/GTM/Pixel/affiliate/sponsored". **Risiko:** auditor dapat menilai bukti pelacak iklan kurang lengkap untuk kelas AUTO 3. **Saran:** jika memang tidak ada GA/GTM/Pixel, dokumentasikan eksplisit "tidak ditemukan" + sertakan bukti negatif (grep HTML), atau turunkan ekspektasi poin. Kode kampanye `mbl/mbl888` adalah bukti affiliate yang sah — pastikan itu ditonjolkan sebagai pengganti.

### 3. LEGAL_INCONSISTENT — perlu bukti inkonsistensi eksplisit
Dossier menyatakan "badge BMM/MGA **tanpa badan hukum maupun nomor izin resmi**". Ini klaim inkonsistensi, tetapi **belum ada kutipan verbatim** yang menunjukkan badge diklaim sebagai lisensi resmi (mis. teks "Licensed by MGA" atau nomor izin). Tanpa kutipan, ini lebih tepat dinilai sebagai *klaim lisensi tanpa verifikasi* (LEGAL_CLAIM) daripada *inkonsistensi terbukti* (LEGAL_INCONSISTENT, SEMI 3). **Saran:** tambahkan kutipan verbatim badge + bukti negatif (tidak ada nomor izin di footer/ToS) agar kelas SEMI 3 berdiri.

### 4. Sinyal klaster — dominan satu kelas (NS)
Hampir semua baris klaster memakai **pola sinyal identik** (NS kembar amy/cody & arturo/mary + LiveChat 20008169 + chatinst sk). Ini memenuhi "≥2 kelas independen" secara formal, tetapi **kelas sinyal yang benar-benar beragam terbatas**: (a) NS/registrar, (b) LiveChat/chatinst, (c) kode merek mbl. **Risiko:** auditor dapat menuduh sinyal "NS kembar" sebagai satu kelas yang dipecah. **Saran:** tegaskan pemisahan kelas — NS ≠ LiveChat-ID ≠ kode kampanye ≠ rel=canonical/amphtml — dan tunjukkan minimal satu anggota yang terhubung lewat **redirect 302 eksplisit** (mblcuan77.click, amanbola2.vip) sebagai kelas sinyal berbeda yang kuat.

### 5. Potensi pelanggaran data pribadi — **AMAN**
Pernyataan integritas menyebut tidak ada NIK/HP/kredensial. Dari kutipan dossier **tidak ditemukan** NIK/HP mentah. ✅ Tidak ada pelanggaran. Satu-satunya data kontak adalah email ketua (`eralsadewa85@gmail.com`) yang memang wajib di submission — bukan data korban.

### 6. Inkonsistensi kecil pada metode
`tools_used` mencantumkan `rdap.org`, tetapi bagian ACTIVE hanya menyebut registrar via NameCheap tanpa kutipan respons RDAP mentah. **Saran:** lampirkan cuplikan RDAP (creation/expiry) di Hal. 4 agar klaim registrar punya jejak alat.

---

## Kesimpulan Pra-Audit
- **Kuat:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, KLASTER_SIG2, KLASTER_3, ADS_REDIRECT.
- **Perlu penguatan:** KLASTER_10 (pastikan 9 baris anggota tampil), ADS_AUDIT (dokumentasikan bukti negatif GA/GTM/Pixel), LEGAL_INCONSISTENT (tambah kutipan verbatim badge).
- **Tidak ada pelanggaran data pribadi.**

*Catatan: ini review pra-audit, bukan skor final. Keputusan akhir di tangan peserta.*
