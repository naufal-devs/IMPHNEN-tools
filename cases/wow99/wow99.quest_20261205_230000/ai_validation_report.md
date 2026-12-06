# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T08:28:40+07:00 WIB

# Review Pra-Audit — SUB-000027 (Tim MEKARA)

## Ringkasan Verifikasi Klaim vs Bukti Dossier

| item_code | Bukti di dossier | Status |
|---|---|---|
| EVID_BASIC | Hal. 4: HTTP 200, SHA-256, screenshot timestamp, registrar | ✅ Kuat |
| EVID_ACTIVE | Hal. 4: header, IP, ASN, NS, permalink | ✅ Kuat |
| EVID_KEYWORD | Hal. 5: daftar kata kunci + kutipan verbatim RTP/deposit/WD | ✅ Kuat |
| EVID_FINGERPRINT | Hal. 4: Cloudflare NS, Dynadot, favicon mmh3 | ✅ Kuat |
| LINK_ALT | Hal. 6: 4 mirror (seed + 3) | ✅ Kuat |
| KLASTER_SIG2 | Hal. 6: ≥2 kelas sinyal (rel_amphtml, 302, registrar) | ✅ Kuat |
| KLASTER_3 | Hal. 6: 5 domain eTLD+1, dedup rapi | ✅ Kuat |
| ADS_REDIRECT | Hal. 9: rantai 302 grouplangit→wow99baru (2 hop) | ✅ Kuat |
| ADS_AUDIT | Hal. 9: Pixel 2840454615985117 ada; **GA/GTM kosong** | ⚠️ Lemah |
| LEGAL_CLAIM | Hal. 9: copyright, badge warranty, peniruan Vijay Sales | ✅ Cukup |
| LEGAL_INCONSISTENT | Hal. 9: © LUFFY88 vs brand WOW99, tanpa badan hukum | ✅ Kuat |

---

## Catatan Kritis

### 1. ⚠️ ADS_AUDIT — klaim "audit pelacak lengkap" tidak sepenuhnya didukung
Dossier hanya menampilkan **Meta Pixel** (`2840454615985117`). Field **GA dan GTM kosong** (tidak ada ID). Klaim "GA/GTM/Pixel/affiliate/sponsored" di tabel item tidak terpenuhi untuk GA/GTM. **Rekomendasi:** turunkan narasi menjadi "Pixel + affiliate link terdeteksi; GA/GTM tidak ditemukan" atau lengkapi bukti GA/GTM jika ada di halaman lain. Risiko: auditor bisa menganggap klaim over-claim.

### 2. ⚠️ Sinyal klaster — potensi ketergantungan (bukan independen penuh)
Empat kelas sinyal yang diklaim (`rel_amphtml`, `shortlink_302`, `registrar_konsisten_dynadot`, `host_aset_dash_takenupload`) **dipakai identik untuk semua anggota klaster** di tabel. Perhatikan:
- `registrar_konsisten_dynadot` hanya berlaku untuk **wow99.quest, grouplangit.com, wow99baru.sbs** — **tidak** untuk `surgawi.wow99-nojaim.com` (GoDaddy) dan `dash.takenupload.org` (NameCheap). Tabel menyesatkan karena menempelkan sinyal yang sama ke semua baris.
- `rel_amphtml` dan `shortlink_302` keduanya berakar dari **satu titik observasi (seed)** — secara metodologis ini **satu kelas sinyal (relasi dari seed)**, bukan dua independen. Klaim "≥2 kelas independen" untuk KLASTER_SIG2 masih bisa dipertahankan via registrar + relasi, tapi **perlu dinyatakan eksplisit** agar tidak dianggap double-counting.

**Rekomendasi:** rapikan tabel per-domain — cantumkan hanya sinyal yang benar-benar berlaku untuk domain tersebut. Ini memperkuat KLASTER_3 (≥3 domain dengan ≥2 kelas) yang sebenarnya sudah valid: wow99.quest (registrar+relasi), grouplangit (registrar+302), wow99baru (registrar+302 target).

### 3. ⚠️ Klaster_claim vs isi tabel — konsistensi
`cluster_claim` di JSON berisi 4 domain (tanpa seed) — **konsisten** dengan narasi "klaster 4 anggota non-seed (5 domain eTLD+1 unik)". ✅ Tidak ada masalah.

### 4. ✅ Privasi — tidak ada pelanggaran NIK/HP
Dossier menyatakan tidak menyertakan NIK/HP/kredensial. Bagian pembayaran (Hal. 5) hanya menyebut metode generik **tanpa nomor rekening/nama bank** — aman. Tidak ditemukan data pribadi mentah. ✅

### 5. ⚠️ Klaim "cloaking Vijay Sales" — bukti tipis
Narasi menyebut cloaking ritel elektronik Vijay Sales, tapi **tidak ada kutipan verbatim atau screenshot konten Vijay Sales** di dossier — hanya disebut di ringkasan dan kolom legal ("peniruan toko Vijay Sales"). **Rekomendasi:** tambahkan kutipan teks/elemen Vijay Sales yang benar-benar tampil (mis. "1 Year Brand Warranty") sebagai bukti eksplisit, atau turunkan klaim menjadi "indikasi cloaking".

### 6. ⚠️ LEGAL_INCONSISTENT — kuat, tapi pastikan "lisensi palsu" vs "tanpa lisensi"
Dossier menulis "Copyright tanpa badan hukum maupun nomor izin resmi" — ini **inkonsistensi/kekosongan klaim**, bukan bukti "lisensi palsu". Untuk skor SEMI 3, sebaiknya pertegas: apakah ada **klaim lisensi yang terbukti palsu** (mis. badge lisensi yang tidak valid), atau murni **tidak ada lisensi**. Dua hal ini berbeda bobot. Bukti © LUFFY88 vs brand WOW99 sudah cukup untuk "identitas tidak konsisten".

### 7. ✅ Integritas & tools
`tools_used` (dnspython, headless-chromium, python-requests, rdap.org) konsisten dengan metode pasif yang dideskripsikan. `ai_used` sesuai format wajib. Tidak ada indikasi modifikasi DOM. ✅

---

## Kesimpulan Pra-Audit (bukan skor final)

- **9 dari 11 klaim** didukung bukti memadai di halaman yang dirujuk.
- **2 klaim perlu perbaikan narasi/bukti:** `ADS_AUDIT` (GA/GTM kosong) dan penguatan bukti **cloaking Vijay Sales**.
- **1 catatan metodologis:** tabel sinyal klaster menempelkan sinyal registrar yang tidak berlaku universal — rapikan agar tidak dianggap over-claim/double-counting.
- **Tidak ada pelanggaran privasi** (NIK/HP) terdeteksi.
- **Tidak ada pelanggaran aturan format** yang terlihat.

**Saran prioritas sebelum submit final:** (1) perbaiki tabel sinyal
