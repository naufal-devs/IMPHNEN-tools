# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T01:45:00+07:00 WIB

# Pra-Audit Review — SUB-000025 (Tim MEKARA)

Berikut pemeriksaan per item_code terhadap bukti di dossier. Saya **tidak** menetapkan skor; ini hanya catatan kesesuaian bukti.

## Ringkasan Cepat
- **Bukti kuat & sesuai:** EVID_BASIC, EVID_ACTIVE, EVID_FINGERPRINT, EVID_KEYWORD, LINK_ALT, KLASTER_SIG2, KLASTER_3, ADS_REDIRECT
- **Perlu perhatian / klaim lemah:** ADS_AUDIT, LEGAL_CLAIM
- **Potensi pelanggaran aturan:** tidak ada NIK/HP mentah — aman. Namun ada catatan integritas kecil (lihat bawah).

---

## Pemeriksaan Per Item

**EVID_BASIC (Hal. 4) — OK**
HTTP 200, screenshot ber-timestamp, SHA-256 body, registrar/NS tercatat. Bukti memadai.

**EVID_ACTIVE (Hal. 4) — OK**
Header respons, IP (104.21.86.85 / 172.67.217.45), ASN/Cloudflare, NS, favicon mmh3 tercatat. Memadai.

**EVID_FINGERPRINT (Hal. 4) — OK**
Registrar NameCheap, Cloudflare NS, favicon mmh3, tema Marketica2 Envato, CDN imagebank.b-cdn.net. Memadai.

**EVID_KEYWORD (Hal. 5) — OK**
Kata kunci (deposit, gacor, slot, withdraw) + kutipan verbatim judol. Memadai. *Catatan kecil:* klaim "RTP" dan "pasaran" disebut di tabel klaim tapi tidak eksplisit muncul di kutipan verbatim — sebaiknya pastikan screenshot Hal. 5 memang menampilkan RTP/pasaran, atau turunkan penyebutan itu.

**LINK_ALT (Hal. 6) — OK**
≥2 mirror terdaftar (fighting.bolaterbulat.com, cutt.ly/csbola234, agamhokistore.com, dll.) dengan screenshot. Memadai.

**KLASTER_SIG2 (Hal. 6) — OK**
≥2 kelas sinyal independen (tracker GA/GTM + template cloaking + tautan DOM/shortlink) per domain. Memadai.

**KLASTER_3 (Hal. 6) — OK, dengan catatan**
≥3 domain dengan ≥2 kelas sinyal terpenuhi (5 domain anggota). **Namun:** sinyal yang dipakai sangat didominasi **satu keluarga tracker (GA G-ZKBVC1X78F + GTM-KGCDGPL6/W8KL5Q5)** dan **satu template Marketica2**. Ini masih sah sebagai "kelas independen" (tracker vs template vs tautan DOM), tetapi secara substantif agak berkorelasi. Bila auditor ketat soal independensi, siapkan argumen bahwa tautan DOM/shortlink cutt.ly adalah kelas sinyal terpisah dari tracker. **Rekomendasi:** pastikan minimal satu domain punya bukti non-tracker yang benar-benar berbeda (mis. redirect cutt.ly terverifikasi per-domain), bukan hanya "berbagi GTM yang sama".

**ADS_REDIRECT (Hal. 9) — OK**
Rantai cutt.ly/csbola234 → 301 → tawk.to LiveChat Bola234 terdokumentasi, ≤5 hop. Memadai. *Catatan:* "Home" hanya 1 hop (summerwren.com 200) — pastikan rantai iklan yang dimaksud memang yang cutt.ly→tawk.to, bukan redirect dari home.

**ADS_AUDIT (Hal. 9) — LEMAH / PERLU PERKUAT**
- GA/GTM tercatat lengkap (G-ZKBVC1X78F, GTM-KGCDGPL6, GTM-W8KL5Q5) ✔
- **AdSense kosong, Meta Pixel kosong** — jadi klaim "GA/GTM/Pixel/affiliate/sponsored" tidak sepenuhnya terpenuhi (Pixel tidak ada).
- Bing UET & Pinterest disebut sebagai "pelacak afiliasi/postback" — ini agak keliru kategori; UET/Pinterest adalah tracker pihak ketiga, bukan afiliasi. **Rekomendasi:** rapikan label, dan jika item ini mensyaratkan Pixel, nyatakan eksplisit "tidak ditemukan Pixel" agar tidak dianggap klaim berlebih.

**LEGAL_CLAIM (Hal. 9) — LEMAH**
- Yang terdokumentasi hanya: "telah berpengalaman lebih dari 10 tahun" dan "This item is licensed 100% GPL."
- **"This item is licensed 100% GPL" adalah lisensi tema Envato (Marketica2), bukan lisensi/legalitas situs judol itu sendiri.** Ini rawan disalahartikan sebagai klaim legal situs.
- **Tidak ada bukti badge 18+, ToS, atau kontak resmi** yang eksplisit di dossier. Item klaim menyebut "lisensi, ToS, badge 18+, kontak resmi" — sebagian besar belum tampak.
- **Rekomendasi:** tambahkan screenshot badge 18+/footer/ToS bila ada; jika tidak ada, turunkan ekspektasi atau tandai sebagai klaim minimal (hanya "10 tahun" + GPL tema).

---

## Catatan Aturan & Integritas
- **NIK/HP korban:** tidak ada data pribadi mentah — aman. Kontak yang muncul hanya email ketua (`eralsadewa85@gmail.com`), yang memang publik. ✔
- **Konsistensi klaim vs bukti:** tabel klaim menyebut "RTP, pasaran" (EVID_KEYWORD) dan "Pixel" (ADS_AUDIT) yang tidak sepenuhnya didukung teks — **potensi klaim berlebih**, bukan pelanggaran, tapi bisa dipersoalkan auditor.
- **Milestone ACT_*:** dossier menyebut "Total Klaim ... 19" dan "Cap klaster 19/20", tetapi **tidak ada item ACT_* eksplisit** di claims.json. Pastikan perhitungan milestone ACT_* memang terpenuhi oleh bukti (mis. ACT_* biasanya butuh bukti tambahan); jika tidak, angka 19 bisa overclaim.
- **Bagian PAY kosong** ("Belum ada data instrumen pembayaran") — tidak diklaim sebagai item, jadi tidak masalah, tapi melemahkan narasi judol secara umum. Bila ada item pembayaran, ini akan jadi celah.

## Rekomendasi Prioritas
1. **Perkuat atau turunkan ADS_AUDIT** — jelaskan Pixel tidak ada; perbaiki label UET/Pinterest.
2. **Perbaiki LEGAL_CLAIM** — pisahkan "GPL tema" dari "legalitas situs"; tambah badge 18+/ToS/kontak bila ada.
3. **Verifikasi EVID_KEY
