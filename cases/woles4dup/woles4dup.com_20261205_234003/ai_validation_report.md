# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T07:59:09+07:00 WIB

# Review Pra-Audit — SUB-000181 (Tim MEKARA)

## 1. Verifikasi item_code → bukti dossier

| item_code | Hal. | Bukti di dossier | Status |
|---|---|---|---|
| EVID_BASIC | 3 | HTTP 200, screenshot ber-timestamp, SHA-256 body, ringkasan | ✅ Kuat |
| EVID_ACTIVE | 3 | Header respons lengkap, IP (104.21.73.3 / 172.67.156.5), NS Cloudflare, registrar PDR | ✅ Kuat |
| EVID_KEYWORD | 4 | Judul verbatim, daftar kata kunci (rtp, gacor, togel, slot, deposit, bank/e-wallet), kutipan verbatim | ✅ Kuat |
| EVID_FINGERPRINT | 3 | Registrar, NS, CDN Cloudflare, favicon mmh3 (kosong!), PHP session | ⚠️ Lihat catatan |
| LINK_ALT | 5 | 6 URL mirror/redirect terdaftar; ≥2 mirror terpenuhi | ✅ Kuat |
| KLASTER_SIG2 | 5 | ≥2 kelas independen (tracker GA4/Pixel, registrar, NS, amphtml, redirect 302, livechat) | ✅ Kuat |
| KLASTER_3 | 5 | 5 domain anggota non-seed + seed, dedup eTLD+1 rapi | ✅ Kuat |
| ADS_REDIRECT | 8 | Dua rantai 302 terdokumentasi, masing-masing 2 hop (≤5) | ✅ Kuat |
| ADS_AUDIT | 8 | GA4 (2), Meta Pixel, affiliate/postback, embed.js | ⚠️ Lihat catatan |
| LEGAL_CLAIM | 8 | "GLI; Copyright tanpa badan hukum/nomor izin" | ⚠️ Lemah |

## 2. Catatan & Peringatan

**a. EVID_FINGERPRINT — field favicon mmh3 kosong.**
Baris "Favicon mmh3" tidak memiliki nilai. Jika fingerprint mengandalkan favicon hash sebagai sinyal, ini perlu diisi atau dihapus agar tidak dianggap klaim menggantung. Sinyal lain (registrar/NS/CDN) sudah cukup, jadi item tetap bisa berdiri — tapi rapikan.

**b. ADS_AUDIT — AdSense kosong.**
Field "AdSense:" kosong. Item ini mensyaratkan audit pelacak lengkap (GA/GTM/Pixel/affiliate/sponsored). GA4 + Pixel + affiliate terpenuhi; **GTM dan sponsored tidak eksplisit**. Sebutkan "tidak ditemukan GTM/sponsored" secara eksplisit agar audit dianggap lengkap, bukan terlewat.

**c. LEGAL_CLAIM — klaim paling lemah.**
Bukti hanya "GLI; Copyright tanpa badan hukum maupun nomor izin resmi". Tidak ada kutipan verbatim badge 18+, ToS, atau kontak resmi yang diminta item. **Rekomendasi:** tambahkan kutipan verbatim elemen legal (mis. teks "18+", link ToS, kontak) atau turunkan ekspektasi poin item ini.

**d. Sinyal klaster — sebagian besar satu kelas dominan.**
Meski KLASTER_SIG2/KLASTER_3 lolos secara formal (≥2 kelas), perhatikan bahwa **tracker identik (GA4 + Pixel) adalah sinyal yang sama** dan muncul di semua domain. Kelas independen riil yang benar-benar beragam: (1) tracker, (2) registrar PDR, (3) redirect 302 dari rdrnwl.net, (4) shared livechat lc1001ai, (5) amphtml. Ini cukup, **tetapi** NS Cloudflare berbeda-beda per domain (kim/todd, darl/rosa, henrik/mina, alexis/elisa) — jangan klaim "NS konsisten" secara longgar; tulis "NS Cloudflare (pair berbeda per domain)". Dossier sudah cukup jujur soal ini, pertahankan.

**e. service.lc1001ai.com — anggota klaster paling lemah.**
Hanya diikat oleh (a) script embed.js dimuat bersama dan (b) tracker identik. Registrar PDR disebut, tapi tidak ada bukti redirect/amphtml langsung. Ini **single-signal-ish** (embed + tracker). Cukup untuk anggota klaster, tapi jangan diberi bobot setara mirror.

**f. Privasi — AMAN.**
Tidak ada NIK/HP mentah korban. Nomor rekening bank **tidak** dicantumkan (dinyatakan eksplisit "tidak ada nomor rekening pada teks") — bagus. Email kontak ketua (eralsadewa85@gmail.com) adalah data tim, bukan korban — wajar.

**g. Konsistensi tanggal.**
`found_at` 2026-12-05T23:40:03+07:00 = 16:40:03 GMT, cocok dengan header `Date: Sat, 05 Dec 2026 16:40:08 GMT`. ✅ Konsisten.

**h. Milestone ACT_* / total 19 poin.**
Dossier menyebut "Total Klaim ... 19" dan "Cap klaster 19/20", tetapi **rincian perhitungan milestone ACT_* tidak dijabarkan** di excerpt. Pastikan halaman rekap menunjukkan penjumlahan eksplisit agar auditor bisa mereproduksi angka 19.

## 3. Ringkasan Prioritas Perbaikan
1. **Isi/hapus favicon mmh3** (EVID_FINGERPRINT).
2. **Lengkapi ADS_AUDIT**: nyatakan eksplisit GTM & sponsored "tidak ditemukan".
3. **Perkuat LEGAL_CLAIM** dengan kutipan verbatim (18+/ToS/kontak) atau sesuaikan klaim.
4. **Turunkan bobot service.lc1001ai.com** dalam narasi klaster (single-signal-ish).
5. **Tampilkan rincian hitung milestone ACT_*** menuju 19 poin.

Tidak ada pelanggaran aturan berat. Klaim inti (EVID_BASIC/ACTIVE/KEYWORD, LINK_ALT, KLASTER_3, ADS_REDIRECT) berdiri kuat. Keputusan akhir tetap di tangan peserta.
