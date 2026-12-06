# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T10:06:26+07:00 WIB

# Pra-Audit Review — SUB-000036 (MEKARA)

Berikut pemeriksaan per item_code terhadap bukti yang benar-benar ada di dossier. Saya tidak memberi skor final; ini hanya penanda kekuatan/kelemahan bukti.

## Ringkasan cepat
- **Bukti kuat & konsisten:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, ADS_REDIRECT.
- **Perlu perhatian / klaim lemah:** KLASTER_SIG2, KLASTER_3, ADS_AUDIT, LEGAL_CLAIM, LEGAL_INCONSISTENT.
- **Potensi pelanggaran aturan:** tidak ada NIK/HP mentah — aman. Tapi ada catatan soal "sinyal klaster tunggal" dan klaim legal yang perlu dipertegas.

---

## Pemeriksaan per item_code

**EVID_BASIC (hal. 3) — OK**
Didukung: HTTP 200, SHA-256 body, screenshot ber-timestamp, registrar/NS. Bukti memadai.

**EVID_ACTIVE (hal. 3) — OK**
Header respons lengkap (Server, x-powered-by, CF-RAY, dll.), IP/ASN, permalink. Kuat.

**EVID_KEYWORD (hal. 4) — OK**
Kata kunci judol eksplisit (slot, rtp, deposit, withdraw, pg soft, pragmatic, slot88/777) + kutipan verbatim judul. Kuat.

**EVID_FINGERPRINT (hal. 3) — OK**
Favicon mmh3, registrar, NS Cloudflare, x-powered-by PHP. Memadai.

**LINK_ALT (hal. 5) — OK**
≥2 mirror terdaftar (iamhumanbandot.pages.dev, sedap.me/hoki2, rajabandotstar17.com). Memenuhi syarat ≥2.

**KLASTER_SIG2 (hal. 5) — ⚠️ LEMAH / PERLU DIPERIKSA**
Klaim "≥2 sinyal dari ≥2 kelas independen". Masalahnya: tabel klaster menampilkan **string kelas sinyal yang identik** untuk keempat domain (`tautan_amphtml_...`, `rantai_redirect_302_...`, `brand_cloaking_template_...`). Ini terlihat seperti **satu rangkaian sinyal yang sama** direplikasi ke semua baris, bukan kelas sinyal yang benar-benar independen. Secara substansi mungkin ada 2–3 kelas (link AMP, redirect chain, brand cloaking), tapi penyajiannya membuat independensi sulit diverifikasi. **Saran: pastikan tiap domain punya minimal satu sinyal yang berdiri sendiri, bukan hanya menyalin label yang sama.**

**KLASTER_3 (hal. 5) — ⚠️ LEMAH (dedup & independensi)**
Butuh "≥3 domain dengan ≥2 kelas sinyal, dedup rapi". Empat domain tercantum, tapi:
- `sedap.me` adalah **shortlink perantara**, bukan domain konten — apakah layak dihitung sebagai anggota klaster atau hanya hop redirect? Perlu justifikasi.
- `iamhumanbandot.pages.dev` dan `iamhumanfilm.com` berbagi aset & judul identik (kuat), tapi kelas sinyalnya lagi-lagi identik di tabel.
- Risiko: klaster tampak seperti **satu rantai redirect tunggal** yang dipecah jadi beberapa "domain", bukan 3 entitas independen. **Perlu bukti bahwa ini benar-benar klaster, bukan sekadar satu jalur.**

**ADS_REDIRECT (hal. 7) — OK**
Rantai `sedap.me/hoki2 (302) → rajabandotstar17.com/register` terdokumentasi, 1 hop (≤5). Memadai. Catatan: "Home" hanya 200 tanpa redirect — konsisten.

**ADS_AUDIT (hal. 7) — ⚠️ LEMAH**
Klaim "audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored". Kenyataannya dossier menyatakan **GA4/UA, GTM, Meta Pixel, AdSense TIDAK ditemukan** di DOM seed maupun AMP. Yang ada hanya shortlink tracking. Jadi "lengkap" itu **audit negatif** (membuktikan ketiadaan), bukan keberadaan pelacak. Ini sah sebagai audit, tapi **jangan diklaim sebagai "pelacak lengkap ditemukan"** — pastikan rubric menerima audit-ketiadaan sebagai bukti.

**LEGAL_CLAIM (hal. 7) — ⚠️ LEMAH**
Diklaim "lisensi, ToS, badge 18+, kontak resmi didokumentasikan". Dossier hanya menyebut: meniru antarmuka Samsung + klaim "Agen Situs Slot 88 Resmi". **Tidak ada bukti eksplisit badge 18+, ToS, atau kontak resmi yang dikutip.** Perlu ditambah kutipan verbatim atau turunkan klaim.

**LEGAL_INCONSISTENT (hal. 7) — ⚠️ LEMAH (semi)**
Klaim "lisensi palsu, entitas/alamat fiktif". Dossier hanya menyatakan "tanpa badan hukum maupun nomor izin yang sah" — ini **argumen ketiadaan**, bukan bukti inkonsistensi positif (mis. nomor lisensi yang berbeda antar halaman, atau alamat yang bertentangan). Untuk item SEMI, sebaiknya tunjukkan **kontradiksi konkret**, bukan sekadar "tidak ada izin".

---

## Catatan aturan & integritas
- **Data pribadi:** ✅ Aman. Tidak ada NIK/HP mentah; hanya email ketua (`eralsadewa85@gmail.com`) yang memang kontak submission, bukan data korban.
- **Klaim "Cap klaster 20/20":** pastikan cap ini tidak menutupi kelemahan independensi sinyal di atas — cap hanya plafon, bukan jaminan.
- **Konsistensi AI:** model Netra disebut untuk ekstraksi/klasifikasi; dossier menyatakan verifikasi manual — konsisten dengan pernyataan integritas.

## Rekomendasi tindakan (untuk peserta)
1. **KLASTER_SIG2/KLASTER_3:** bedakan label sinyal per domain; buktikan independensi (bukan satu rantai redirect yang dipecah). Pertimbangkan apakah `sedap.me` layak sebagai anggota klaster.
2. **ADS_AUDIT:** perjelas bahwa ini audit-ketiadaan pelacak; jangan klaim "lengkap ditemukan".
3. **LEGAL_CLAIM:** tambahkan kutipan badge 18+/ToS/kontak, atau turunkan cakupan klaim.
4. **LEGAL_INCONSISTENT:** tunjukkan kontradiksi konkret (nomor izin/entitas/alamat yang bertabrakan), bukan hanya
