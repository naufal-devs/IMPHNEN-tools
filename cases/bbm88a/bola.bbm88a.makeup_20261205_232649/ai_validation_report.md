# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T06:40:53+07:00 WIB

# Pra-Audit Review — SUB-000156 (MEKARA)

## Ringkasan
Dossier cukup rapi dan metodologis. Namun ada **beberapa klaim yang buktinya tidak sepenuhnya tertutup di dalam teks dossier** (terutama karena dossier terpotong di bagian klaster), serta **satu klaim yang secara eksplisit berstatus SEMI** dan bergantung pada interpretasi. Berikut rincian per item.

---

## Per Item Code

### ✅ EVID_BASIC (hal. 4) — Cukup
Tersedia URL final, HTTP 200, SHA-256 body, screenshot ber-timestamp, DNS A/NS, registrar, favicon mmh3. Bukti dasar lengkap.

### ✅ EVID_ACTIVE (hal. 4) — Cukup
Header respons mentah lengkap (CF-RAY, Server, Set-Cookie, CSP, dll.), IP/ASN (Cloudflare), timestamp. Memenuhi "aktif saat diperiksa".

### ✅ EVID_KEYWORD (hal. 5) — Cukup
Kata kunci judol terdeteksi (deposit, togel, parlay, sbobet, casino, RTP, 18+, dll.) + kutipan verbatim judul & konten. Kuat.

### ✅ EVID_FINGERPRINT (hal. 4) — Cukup
Favicon mmh3, NS Cloudflare, registrar NameCheap, TLS SAN. Memadai.

### ⚠️ LINK_ALT (hal. 6) — Perlu konfirmasi
Dossier menyebut "Link Alternatif / Mirror" dengan ≥2 mirror (linkbbm88.blog, link.bolaparlay.team, bbm88.io, dst.). **Namun bukti bahwa halaman link alternatif itu sendiri menampilkan ≥2 mirror** tidak terlihat eksplisit di kutipan — yang ada adalah daftar mirror dari sisi seed. Pastikan screenshot hal. 6 memang memperlihatkan halaman link-alt yang memuat ≥2 mirror, bukan sekadar daftar URL di dossier.

### ⚠️ KLASTER_SIG2 (hal. 6) — Perlu kehati-hatian
Klaim "≥2 sinyal dari ≥2 kelas independen". Di tabel, **semua domain anggota memakai string kelas sinyal yang identik** (tracker_identik + ns_cloudflare_kembar + rel_canonical/amphtml + shared_subinfra). Secara teknis ini multi-kelas, **tetapi banyak sinyal berakar pada satu sumber yang sama** (keluarga NS Cloudflare hera/jay/emily/randy/matias/tegan + registrar NameCheap + 4 tracker identik). Risiko: **single-cluster signal** — jika tracker & NS berasal dari satu operator yang sama, "independensi" kelas bisa dipertanyakan. Secara aturan biasanya lolos, tapi sebutkan di catatan bahwa kelas sinyalnya berkorelasi.

### ⚠️ KLASTER_3 (hal. 6) — Perlu dedup eksplisit
Klaim "≥3 domain dengan ≥2 kelas sinyal, dedup rapi". Dossier **tidak menampilkan bukti dedup** (mis. tabel eTLD+1 unik vs subdomain). Perhatikan: `bbm88.antipenipu.com`, `bbm88.kontak-kami.com`, `bbm88.gambar.site` adalah **subdomain dari domain berbeda** (antipenipu.com, kontak-kami.com, gambar.site) — jadi eTLD+1-nya berbeda, ini benar. Tapi pastikan tidak ada double-count subdomain dalam satu eTLD+1. Tampilkan langkah dedup agar klaim kuat.

### ⚠️ KLASTER_10 (hal. 6) — **Bukti terpotong**
Dossier **terputus di tengah baris `hasilbola.id`** ("tracker_identik_ga4_G-L1X..."). Artinya bukti konkret untuk **2 domain terakhir** (hasilbola.id dan seterusnya hingga 10) **tidak terbaca lengkap** di excerpt. Secara hitungan: cluster_claim berisi 10 domain + seed = 11 eTLD+1 unik → memenuhi ≥10. **Tapi verifikasi per-domain untuk anggota ke-9 dan ke-10 tidak terlihat.** Minta peserta memastikan halaman 6 memuat bukti lengkap untuk **semua 10 domain anggota**, bukan hanya 8 pertama.

### ⚠️ ADS_REDIRECT (hal. 9) — Perlu konfirmasi rantai ≤5 hop
Dossier menyebut rantai redirect (bbm88.io → bola.bbm88a.makeup; rtpbbm88.eurosbobet.lat → bbm88rtp.lat; bbm88.antipenipu.com/HASILSCORE/ → hasilbola.id). Ini **redirect antar-domain klaster**, bukan jelas "redirect iklan". Klaim item adalah "rantai redirect **iklan** ke mirror". Pastikan hal. 9 memang mendokumentasikan rantai dari **klik iklan/sponsored** (bukan hanya 301/302 antar mirror), dan hitung hop-nya eksplisit ≤5.

### ⚠️ ADS_AUDIT (hal. 9) — Sebagian terbukti
4 pelacak identik terdokumentasi (GA4, GTM, Meta Pixel, TikTok Pixel). Klaim item menyebut "GA/GTM/Pixel/**affiliate/sponsored**". **Bukti affiliate/sponsored tidak terlihat** di excerpt — hanya 4 tracker. Jika affiliate/sponsored tidak ada, klaim "lengkap" bisa lemah. Konfirmasi apakah memang ada tag affiliate/sponsored, atau sesuaikan cakupan klaim.

### ✅ LEGAL_CLAIM (hal. 9) — Cukup
Klaim lisensi ("lisensi resmi dari Sbobet88"), badge 18+/BMM/GLI/MGA, kontak resmi (hub kontak) terdokumentasi. Memadai.

### ⚠️ LEGAL_INCONSISTENT (hal. 9) — **Kelas SEMI, perlu bukti eksplisit**
Ini satu-satunya klaim **SEMI** (bukan AUTO). Dossier menyatakan inkonsistensi: "lisensi resmi dari Sbobet88" + badge 18+/BMM/GLI/MGA **tanpa badan hukum maupun nomor izin resmi**. Ini argumen yang wajar, **tetapi**:
- "Lisensi dari Sbobet88" secara harfiah bisa jadi benar (Sbobet88 sebagai pemilik lisensi, BBM88 sebagai agen) — jadi inkonsistensinya harus dibingkai sebagai **"mengklaim lisensi resmi tanpa nomor izin/badan hukum yang dapat diverifikasi"**, bukan "lisensi palsu" mutlak.
- Pastikan hal. 9 menampilkan **kutipan verbatim** klaim lisensi + **bukti ketiadaan** nomor izin (mis
