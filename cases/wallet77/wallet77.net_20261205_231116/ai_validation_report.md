# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T10:57:59+07:00 WIB

# Pra-Audit Review — SUB-000044 (MEKARA, wallet77.net)

Berikut pemeriksaan per item_code terhadap bukti di dossier. Saya tidak memberi skor final; ini catatan kesesuaian bukti dan risiko.

## Ringkasan cepat
- **Bukti kuat & sesuai:** EVID_BASIC, EVID_ACTIVE, EVID_FINGERPRINT, LINK_ALT, ADS_REDIRECT (sebagian), LEGAL_CLAIM.
- **Perlu perhatian / klaim lemah:** EVID_KEYWORD, KLASTER_SIG2, KLASTER_3, ADS_AUDIT.
- **Potensi pelanggaran aturan:** tidak ada NIK/HP mentah — aman. Tapi ada isu "klaim vs bukti" pada beberapa item.

---

## Per item_code

**EVID_BASIC (Hal. 3) — OK**
Ada HTTP 200, SHA-256 body, screenshot ber-timestamp, registrar. Sesuai.

**EVID_ACTIVE (Hal. 3) — OK**
Header respons, IP (23.27.200.25), NS, registrar tercantum. Catatan: **ASN tidak eksplisit disebut** padahal kelas klaim menyebut "header, IP, ASN". ASN hanya tersirat lewat IP. Sebaiknya pastikan ASN benar-benar tertulis di halaman 3, atau turunkan klaim.

**EVID_FINGERPRINT (Hal. 3) — Sebagian**
Ada registrar, NS, favicon mmh3, server nginx. Namun kelas klaim menyebut "framework, tema/vendor, hosting, registrar, CDN". **Framework/tema/vendor dan CDN tidak eksplisit** di excerpt (Cloudflare hanya muncul sebagai NS magdalenas.top, bukan CDN seed). Cek apakah halaman 3 memuatnya; jika tidak, klaim ini overreach.

**EVID_KEYWORD (Hal. 4) — LEMAH / RISIKO**
Kelas klaim: "kata kunci, RTP, deposit/WD, bonus, pasaran". Yang benar-benar terbukti di kutipan: **rtp, slot, daftar, masuk, jitu99**. **"deposit/WD", "bonus", dan "pasaran" tidak muncul** di kutipan verbatim. Judul & paragraf hanya bicara RTP secara edukatif. Ini titik paling rawan — kategori "judol" bersandar pada kata "RTP Slot" saja, tanpa bukti transaksional (deposit/WD/bonus). Pertimbangkan menambah kutipan yang memuat istilah tersebut, atau akui klaim lebih sempit.

**LINK_ALT (Hal. 5) — OK**
Ada ≥2 mirror (pages.dev, magdalenas.top, jitu99.makeup). Sesuai.

**KLASTER_SIG2 (Hal. 5) — Perlu verifikasi independensi**
Klaim "≥2 sinyal dari ≥2 kelas independen". Tapi sinyal yang didaftar untuk tiap domain **identik dan saling terkait**: (a) tautan amphtml, (b) rantai redirect 302, (c) registrar kembar NameSilo. Masalahnya: (a) dan (b) sama-sama **sinyal tautan/redirect** — berpotensi dianggap **satu kelas**, bukan dua. Yang benar-benar kelas berbeda hanya "registrar kembar". **NameSilo adalah registrar masif** — kesamaan registrar sendirian lemah sebagai sinyal. Rekomendasi: pastikan ada sinyal kelas lain yang benar-benar independen (mis. favicon mmh3 sama, TLS SAN sama, konten/aset identik) dan tulis eksplisit.

**KLASTER_3 (Hal. 5) — RISIKO "klaster tunggal"**
Butuh ≥3 domain dengan ≥2 kelas sinyal, dedup rapi. Yang tersedia 4 domain, tapi:
- **wallet77net-paitoangka.pages.dev** adalah subdomain `*.pages.dev` — secara eTLD+1 **bukan domain terpisah** dari sudut registrasi; ini mirror AMP dari seed, bukan entitas independen. Bisa dianggap "domain yang sama" oleh auditor ketat.
- **jitu99.makeup** hanya terhubung lewat **redirect dari magdalenas.top**, bukan sinyal langsung dari seed. Kelas sinyalnya bergantung pada rantai yang sama.
- Semua sinyal bertumpu pada **satu jalur**: seed → amphtml/magdalenas → jitu99. Ini pola **klaster tunggal (single-chain)**, bukan bukti jaringan multi-arah. Jika satu mata rantai (mis. redirect 302) gugur, klaster runtuh.

Saran: cari sinyal silang tambahan (mis. favicon mmh3 identik antar domain, canonical saling menunjuk, aset gambar/JS sama) agar ≥2 kelas benar-benar independen dan tidak sekadar satu rantai redirect.

**ADS_REDIRECT (Hal. 8) — Sebagian**
Ada rantai redirect terdokumentasi: magdalenas.top (302) → jitu99.makeup, 1 hop (≤5). **Tapi ini redirect router, bukan "redirect iklan"** — tidak ada bukti iklan (AdSense/affiliate) yang memicu redirect. Kelas klaim menyebut "rantai redirect iklan". Jika tidak ada iklan, klaim ini bisa dipersoalkan sebagai **redirect biasa, bukan iklan**. Pertimbangkan justifikasi atau turunkan.

**ADS_AUDIT (Hal. 8) — LEMAH / kemungkinan tidak terpenuhi**
Kelas klaim: "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored". Faktanya dossier menyatakan **GA, GTM, Meta Pixel, dan AdSense TIDAK ditemukan**. Jadi "audit lengkap" di sini artinya "sudah diaudit dan hasilnya kosong" — itu sah sebagai *audit*, tetapi **tidak ada pelacak yang terbukti**. Jika rubric mengharapkan keberadaan pelacak, item ini berisiko. Yang tersisa hanya "funnel tautan keluar router". Perjelas bahwa klaim = "audit dilakukan (hasil: nihil)", bukan "pelacak ditemukan".

**LEGAL_CLAIM (Hal. 8) — OK (lemah tapi sah)**
Ada menu Tentang Kami/Pusat Bantuan/Hubungi Kami, tanpa badan hukum/izin. Sesuai "didokumentasikan". Catatan: **badge 18+ tidak disebut** — kelas klaim menyebut "badge 18+". Jika tidak ada, sebut eksplisit "tidak ditemukan" agar tidak dianggap klaim palsu.

---

## Isu lintas-item
1. **Kategori "judol" tipis.** Bukti terkuat hanya frasa "RTP Slot" di judul + paragraf edukatif. Tidak ada deposit/WD/bonus/pasaran yang terbukti. Untuk domain berlabel jud
