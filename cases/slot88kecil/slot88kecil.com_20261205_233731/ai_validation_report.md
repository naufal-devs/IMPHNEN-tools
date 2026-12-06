# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T10:45:45+07:00 WIB

# Pra-Audit Review — SUB-000177 (MEKARA)

Berikut pemeriksaan tiap `item_code` terhadap bukti di dossier. Saya tidak memberi skor final; ini hanya catatan kesiapan bukti.

## Ringkasan cepat
- **Bukti kuat:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, ADS_REDIRECT.
- **Perlu perhatian / klaim lemah:** KLASTER_SIG2, KLASTER_3, ADS_AUDIT, LEGAL_CLAIM, LEGAL_INCONSISTENT.
- **Potensi pelanggaran aturan:** tidak ada NIK/HP mentah — aman. Tapi ada isu **klaster tunggal** dan **klaim legal yang tidak benar-benar "inkonsisten"**.

---

## Per-item

**EVID_BASIC (Hal. 3) — OK**
HTTP 200, screenshot ber-timestamp, SHA-256 body, registrar/NS. Bukti memadai.

**EVID_ACTIVE (Hal. 3) — OK**
Header respons, IP/ASN (Cloudflare), CF-RAY, timestamp. Memadai. Catatan kecil: "permalink arsip" disebut di tabel klaim tapi tidak terlihat eksplisit di excerpt — pastikan ada di halaman 3.

**EVID_KEYWORD (Hal. 4) — OK**
Kata kunci (withdraw, judi bola, sbobet, slot88, dll.) + kutipan verbatim judol. Kuat. Catatan: "RTP" dan "deposit/WD" disebut di tabel klaim, tapi di kutipan verbatim yang tampil hanya "penarikan dana/withdraw" — **RTP tidak terlihat** di excerpt. Pastikan RTP benar-benar ada di halaman 4, atau turunkan klaim.

**EVID_FINGERPRINT (Hal. 3) — OK**
Favicon mmh3, registrar, NS, TLS SAN, crt.sh. Memadai.

**LINK_ALT (Hal. 5) — OK**
Ada ≥2 mirror (ayuka.me/mwsutama, thismawar.name, win-solution.html). Memenuhi syarat.

**KLASTER_SIG2 (Hal. 5) — ⚠️ LEMAH / RISIKO KLASTER TUNGGAL**
Ini titik paling rawan. Ketiga "kelas sinyal independen" yang diklaim (tautan amphtml, redirect 302, brand cloaking + blokir gambling) **semuanya berasal dari satu rantai yang sama**: slot88kecil → ayuka.me → thismawar.name. Itu pada dasarnya **satu jalur redirect**, bukan sinyal independen dari kelas berbeda. Secara teknis "kelas" berbeda (link vs redirect vs cloaking), tapi auditor bisa berargumen ini **sinyal klaster tunggal** yang dipecah. Perkuat dengan sinyal yang benar-benar independen, mis.:
- kesamaan favicon/mmh3 atau TLS SAN antar domain,
- kesamaan registrar/NS pola,
- kesamaan brand "MAWARSLOT" di konten,
- kesamaan GTM/Pixel (tapi lihat catatan ADS_AUDIT di bawah — ini justru warisan Kompas).

**KLASTER_3 (Hal. 5) — ⚠️ LEMAH**
Butuh **≥3 domain dengan ≥2 kelas sinyal, dedup rapi**. Masalahnya:
- `ayuka.me` adalah **shortlink router** (302), bukan domain konten — apakah layak dihitung sebagai "domain anggota klaster"? Bisa diperdebatkan.
- Ketiga domain berbagi **sinyal yang sama persis** (tiga sinyal identik diduplikasi di tabel). Itu bukan "≥2 kelas sinyal independen per domain" — itu satu set sinyal yang di-copy ke tiga baris. **Dedup belum benar-benar rapi.**
- Rekomendasi: tunjukkan sinyal berbeda per domain (mis. thismawar.name punya bukti blokir ISP + konten MAWARSLOT sendiri; ayuka.me punya bukti shortlink; slot88kecil punya bukti cloaking Kompas) agar tiap domain punya kelas sinyal yang genuinely berbeda.

**ADS_REDIRECT (Hal. 7) — OK**
Rantai 302 ayuka.me → thismawar.name terdokumentasi, 1 hop (≤5). Memadai. Catatan: "Home" hanya 1 hop 200 — pastikan rantai iklan yang dimaksud memang yang 302 ini, bukan redirect beranda.

**ADS_AUDIT (Hal. 7) — ⚠️ LEMAH / BERISIKO DITOLAK**
Ini **kontradiksi internal yang serius**. Klaim: "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored." Tapi dossier sendiri menyatakan:
> "skrip GTM-PT7PC4 & Meta Pixel ... berasal dari salinan markup Kompas.com yang di-cloning (**bukan milik operator judol**), tidak ditemukan GA4/AdSense khusus milik MAWARSLOT."

Jadi GTM & Pixel **bukan bukti pelacak operator judol** — itu artefak cloaking. Yang benar-benar milik operator hanyalah shortlink affiliate `ayuka.me/mwsutama`. **GA kosong, AdSense kosong.** Klaim "lengkap" (GA/GTM/Pixel/affiliate/sponsored) tidak terpenuhi. Saran: turunkan narasi ke "affiliate tracking + GTM/Pixel warisan template (dicatat sebagai bukan milik operator)" atau siapkan argumen kuat mengapa tetap dihitung.

**LEGAL_CLAIM (Hal. 7) — ⚠️ LEMAH**
Klaim: "Klaim lisensi, ToS, badge 18+, kontak resmi didokumentasikan." Yang tampil di kutipan hanya narasi "terverifikasi / Protection+ / enkripsi" — **tidak terlihat lisensi eksplisit, tidak terlihat badge 18+, tidak terlihat kontak resmi**. Pastikan elemen-elemen itu benar-benar ada di halaman 7, atau sesuaikan klaim.

**LEGAL_INCONSISTENT (Hal. 7) — ⚠️ PALING LEMAH**
Kelas SEMI (3 poin) menuntut **inkonsistensi terbukti**: lisensi palsu, entitas/alamat fiktif. Yang ada di dossier hanya klaim pemasaran ("terverifikasi", "Protection+", "enkripsi terbaru") — itu **klaim generik, bukan inkonsistensi yang dibuktikan**. Tidak ada perbandingan "klaim X vs fakta Y". Untuk memenangkan ini, butuh bukti kontradiksi konkret, mis.:
- mengklaim "portal resmi SBOBET" tapi tidak ada lisensi/entitas yang bisa diver
