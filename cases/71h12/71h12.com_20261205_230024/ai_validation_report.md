# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T09:44:22+07:00 WIB

# Pra-Audit Review — SUB-000028 (Tim MEKARA, seed 71h12.com)

Berikut pemeriksaan tiap `item_code` terhadap bukti di dossier. Saya tidak memberi skor final; ini hanya catatan kesiapan.

## Ringkasan cepat
- **Bukti kuat & konsisten:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, KLASTER_SIG2, KLASTER_3, KLASTER_10, ADS_REDIRECT, LEGAL_CLAIM.
- **Perlu perhatian / klaim lemah:** **ADS_AUDIT** (paling rawan), **LEGAL_INCONSISTENT** (argumen tipis), dan catatan **klaster tunggal** pada beberapa item.

---

## Per item

**EVID_BASIC (hal. 5) — OK.** Ada status HTTP 200, screenshot ber-timestamp, SHA-256 body, URL final. Bukti memadai.

**EVID_ACTIVE (hal. 5) — OK.** Header respons, IP (104.18.26.182/27.182), CF-Ray, registrar Gransy tercatat. Catatan kecil: **NS kosong** ("NS:" tanpa nilai) — tidak fatal, tapi akan lebih rapi bila diisi.

**EVID_KEYWORD (hal. 7) — OK.** Kata kunci (slot, deposit, penarikan, vip, jackpot, pg, pp, jili) + kutipan verbatim promo. Kuat.

**EVID_FINGERPRINT (hal. 5) — OK.** Favicon mmh3 934849895, registrar, Cloudflare/R2, aset 71Hfang.png. Memadai.

**LINK_ALT (hal. 8) — OK.** ≥2 mirror terdaftar (jauh lebih dari 2). Memenuhi.

**KLASTER_SIG2 / KLASTER_3 / KLASTER_10 (hal. 8) — OK secara isi, tapi ada isu "sinyal tunggal".**
- Klaster 14 domain terverifikasi, jauh di atas ambang 10.
- **Peringatan penting:** kelas sinyal yang diklaim "independen" sebenarnya **sangat berkorelasi** — `tenantId 5471847`, `favicon mmh3 934849895`, `71Hfang.png`, dan `registrar Gransy` semuanya berasal dari **satu konfigurasi `window.__APP_CONFIG__` yang sama**. Ini pada dasarnya **satu sinyal arsitektural**, bukan beberapa kelas independen. Yang benar-benar berbeda kelas hanyalah: (a) redirect 302 rotator, (b) konfigurasi tenant/branding, (c) favicon hash. Pastikan narasi tidak menggelembungkan "3 kelas independen" dari sumber yang sama — auditor bisa menandai ini sebagai **klaim kelas sinyal yang di-double-count**.

**ADS_REDIRECT (hal. 12) — OK.** Rantai 71h12.com (302) → gj2lme.com (200), 2 hop, ≤5 hop. Terdokumentasi.

**ADS_AUDIT (hal. 12) — ⚠️ KLAIM LEMAH / BERPOTENSI TIDAK TERPENUHI.**
- Dossier sendiri menyatakan: *"Google Analytics (GA4/UA), Google Tag Manager, Meta Pixel, dan Google AdSense **tidak ditemukan** pada DOM SPA."*
- Item ini menuntut "audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored". Jika **tidak satu pun** pelacak standar ditemukan, dasar klaim menjadi **"ketiadaan" (negative evidence)**, bukan keberadaan. Yang tersisa hanya `window.__APP_CONFIG__` (tenantId) — itu **konfigurasi aplikasi, bukan pelacak iklan**.
- **Rekomendasi:** tegaskan di narasi bahwa audit dilakukan dan hasilnya "nol pelacak pihak ketiga" (temuan valid), atau turunkan ekspektasi klaim. Jika rubric mensyaratkan minimal satu pelacak hadir, item ini berisiko gugur.

**LEGAL_CLAIM (hal. 12) — OK.** Klaim lisensi Curaçao, nomor lisensi GLH-OCCHKTW0666862023, badge 18+, entitas 71H N.V. terdokumentasi verbatim. Memadai.

**LEGAL_INCONSISTENT (hal. 12) — ⚠️ ARGUMEN TIPIS.**
- Dossier **mengutip klaim legal** tapi **tidak menunjukkan bukti inkonsistensinya secara eksplisit**. Tidak ada perbandingan "klaim X vs fakta Y" (mis. lisensi tidak ditemukan di registry Curaçao, atau alamat Zuikertuin Tower tidak cocok).
- Yang ada hanya teks klaim. **Inkonsistensi harus dibuktikan, bukan diasumsikan.** Saat ini item ini bergantung pada pembaca yang menyimpulkan sendiri.
- **Rekomendasi:** tambahkan satu baris bukti tandingan (mis. hasil cek nomor lisensi, atau kontradiksi entitas/alamat). Tanpa itu, klaim SEMI ini rawan ditolak.

---

## Catatan kepatuhan & integritas
- **Data pribadi (NIK/HP):** ✅ **Aman.** Tidak ada NIK/HP korban di dossier. Kontak yang muncul (`eralsadewa85@gmail.com`, `abuse@regtons.com`) adalah kontak tim/registrar, bukan data korban. Sesuai pernyataan integritas.
- **Kontak ketua** konsisten antara header dan claims.json. OK.
- **`ai_used`** tercatat jelas (deepseek via Netra) dan dossier menyatakan verifikasi manual — sesuai aturan transparansi AI.

## Isu struktural kecil (non-penentu)
- **`[SEC:PAY]` kosong** ("Belum ada data instrumen pembayaran"). Tidak ada item_code yang mengklaim pembayaran, jadi tidak menggugurkan klaim — tapi melemahkan narasi "judol" bila ingin diperkuat (deposit/WD disebut di keyword, tapi tak ada bukti halaman deposit).
- **`[SEC:ACTION]` kosong** — belum ada tiket abuse. Tidak ada item_code terkait, jadi aman, tapi lengkapi bila rubric menghargai tindak lanjut.
- **NS kosong** di bagian ACTIVE — rapikan.
- **Duplikasi header tabel klaim** ("Total Klaim... Cap klaster 20/20" muncul dua kali) — kosmetik, tapi bisa membingungkan auditor.

---

## Kesimpulan pra-audit
Dari 12 item: **10 tampak terpenuhi dengan bukti memadai**, **2 perlu perbaikan** sebelum diajukan:
1. **ADS_AUDIT** — perjelas
