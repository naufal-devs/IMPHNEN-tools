# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T00:47:23+07:00 WIB

# Pra-Audit Review — SUB-000014 (MEKARA)

Berikut pemeriksaan tiap `item_code` terhadap bukti di dossier. Saya tidak memberi skor final; ini hanya catatan kesesuaian bukti dan risiko.

## Ringkasan per item_code

| item_code | Bukti di dossier | Status |
|---|---|---|
| EVID_BASIC | Hal. 4: HTTP 200, SHA-256 body, screenshot ber-timestamp | ✅ Didukung |
| EVID_ACTIVE | Hal. 4: header respons, IP (104.21.61.212 / 172.67.215.101), NS Cloudflare, registrar NameCheap | ✅ Didukung (ASN tidak eksplisit, lihat catatan) |
| EVID_KEYWORD | Hal. 5: judul, kata kunci (gacor, rtp, slot, togel, dll), kutipan verbatim RTP 97.7%, deposit/WD | ✅ Didukung |
| EVID_FINGERPRINT | Hal. 4: favicon mmh3, NS/registrar, Cloudflare (CDN/hosting) | ⚠️ Sebagian — "framework/tema/vendor" tidak eksplisit |
| LINK_ALT | Hal. 6: daftar mirror ≥2 (7 domain) | ✅ Didukung |
| KLASTER_SIG2 | Hal. 6: ≥2 kelas sinyal (tracker + mirror) | ⚠️ Lihat catatan independensi sinyal |
| KLASTER_3 | Hal. 6: 7 domain, tiap domain 2 kelas sinyal | ⚠️ Lihat catatan independensi sinyal |
| ADS_AUDIT | Hal. 8: GA G-V3KF10HVTP, GTM-M3K8CV3N | ⚠️ Sebagian — Pixel/affiliate/sponsored kosong |
| ADS_STORE | Hal. 8: APK https://apk.spvbo.com/visabet88.apk (HTTP 200, 5.05 MB) | ✅ Didukung |
| LEGAL_CLAIM | Hal. 8: klaim "agen resmi", "bandar terpercaya", "Lisensi VISABET88" | ⚠️ Lemah — lihat catatan |

## Catatan penting (perlu perhatian peserta)

**1. Klaster — sinyal tidak benar-benar independen (risiko tinggi).**
Untuk semua domain anggota, dua "kelas sinyal" yang diklaim adalah `content_tracker_atau_favicon_apk` dan `mirror_atau_klaster_terverifikasi`. Namun bukti konkretnya untuk semua domain identik: GA/GTM yang sama, canonical yang sama (`visabet88indo.net`), dan APK yang sama. Ini pada dasarnya **satu sinyal (tracker bersama) yang dihitung dua kali**. Untuk KLASTER_SIG2/KLASTER_3, pastikan ada kelas sinyal yang benar-benar berbeda (mis. favicon mmh3 vs tracker vs canonical vs TLS SAN). Saat ini favicon mmh3 hanya tercatat untuk seed, bukan tiap domain — jadi klaim "favicon_apk" untuk domain anggota belum terbukti per-domain.

**2. EVID_ACTIVE — ASN tidak tercantum.**
Dasar klaim menyebut "header, IP, ASN, permalink arsip". Header & IP ada; **ASN tidak eksplisit** dan **permalink arsip tidak terlihat** di kutipan. Tambahkan atau sesuaikan dasar klaim.

**3. EVID_FINGERPRINT — framework/tema/vendor tidak eksplisit.**
Yang ada: favicon mmh3, NS, registrar, Cloudflare. "Framework/tema/vendor" tidak disebut. Bisa lolos jika Cloudflare dianggap hosting/CDN, tapi framework/tema belum ada bukti.

**4. ADS_AUDIT — tidak lengkap.**
Dasar klaim: "GA/GTM/Pixel/affiliate/sponsored". Yang terbukti hanya GA & GTM; **Pixel, affiliate, sponsored kosong** (baris "AdSense: | Pixel:" kosong). Jika aturan menuntut keempatnya, ini klaim lemah — pertimbangkan turunkan atau lengkapi bukti.

**5. LEGAL_CLAIM — klaim lemah.**
"Lisensi VISABET88" hanya frasa, tanpa nomor lisensi, tanpa link ToS, tanpa badge 18+ eksplisit, tanpa kontak resmi di halaman. Dasar klaim menyebut "lisensi, ToS, badge 18+, kontak resmi" — sebagian besar belum terdokumentasi. Risiko ditolak.

**6. Potensi pelanggaran data pribadi — AMAN.**
Tidak ada NIK/HP mentah. Kontak yang muncul (`eralsadewa85@gmail.com`, `abuse@namecheap.com`) adalah kontak tim/registrar, bukan data korban. ✅

**7. Inkonsistensi kecil.**
- `found_at` 2026-12-06T00:43:18+07:00, tapi header `Date` server "Sat, 05 Dec 2026 17:20:22 GMT" (= 06 Des 00:20 WIB) — konsisten, hanya perlu dicatat bahwa timestamp screenshot = waktu capture, bukan waktu server.
- Bagian ACTION: "Belum ada tindakan/tiket abuse" — pastikan ini tidak memengaruhi item yang mensyaratkan tiket.

## Rekomendasi tindakan peserta
- Perkuat bukti independensi sinyal klaster (tunjukkan favicon mmh3 / TLS SAN / canonical per domain, bukan hanya tracker bersama).
- Lengkapi atau sesuaikan dasar klaim EVID_ACTIVE (ASN, arsip), EVID_FINGERPRINT (framework/tema), ADS_AUDIT (Pixel/affiliate), LEGAL_CLAIM (nomor lisensi/ToS/badge 18+).
- Pertimbangkan menurunkan klaim yang tidak terpenuhi penuh agar tidak menimbulkan risiko audit.

Keputusan akhir tetap di tangan peserta.
