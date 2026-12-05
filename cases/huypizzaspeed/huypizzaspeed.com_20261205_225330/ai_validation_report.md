# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T01:07:41+07:00 WIB

# Pra-Audit Review — SUB-000016 (MEKARA)

Berikut pemeriksaan tiap `item_code` terhadap bukti di dossier. Saya **tidak** menetapkan skor; ini catatan untuk keputusan Anda.

## Ringkasan per item_code

| item_code | Bukti di dossier | Status |
|---|---|---|
| EVID_BASIC | Hal. 4: HTTP 200, SHA-256, screenshot ber-timestamp | ✅ Kuat |
| EVID_ACTIVE | Hal. 4: header, IP, ASN/Cloudflare, registrar GoDaddy | ✅ Kuat |
| EVID_KEYWORD | Hal. 5: judul, kata kunci (deposit/gacor/maxwin/slot/togel), kutipan verbatim | ✅ Kuat |
| EVID_FINGERPRINT | Hal. 4: favicon mmh3, NS Cloudflare, registrar | ⚠️ Lihat catatan |
| LINK_ALT | Hal. 6: daftar mirror ≥2 | ✅ Kuat |
| KLASTER_SIG2 | Hal. 6: tabel kelas sinyal | ⚠️ Lihat catatan |
| KLASTER_3 | Hal. 6: 5 domain anggota | ⚠️ Lihat catatan |
| ADS_REDIRECT | Hal. 8: rantai redirect terdokumentasi (≤5 hop) | ✅ Kuat |
| ADS_STORE | Hal. 8: 3 URL APK CloudFront/S3 | ✅ Kuat |
| LEGAL_CLAIM | Hal. 8: ©2026, 18+, "Bersertifikasi Tanggung Jawab Bermain" | ⚠️ Lihat catatan |

## Catatan penting (perlu perhatian)

**1. KLASTER_SIG2 & KLASTER_3 — sinyal tampak tidak independen (risiko klaster tunggal).**
Tabel di Hal. 6 memberi label kelas sinyal yang **identik untuk semua domain**: `amphtml_dan_redirect_g66moon` dan `apk_dan_identitas_konten_gacor66`. Artinya semua anggota klaster dihubungkan oleh **dua kelas yang sama** (redirect g66moon + APK/identitas GACOR66), bukan kelas yang benar-benar berbeda per domain. Ini berpotensi dibaca sebagai **sinyal klaster tunggal** (satu jalur redirector + satu APK yang sama). Untuk KLASTER_3 yang mensyaratkan "≥2 kelas sinyal" per domain, pastikan Anda bisa menunjukkan bahwa kedua kelas itu memang **independen** (mis. redirect ≠ APK ≠ aset m-g.io/istanacasino.com ≠ favicon mmh3). Bukti aset `m-g.io/istanacasino.com` dan favicon mmh3 sebenarnya tersedia — sebaiknya dieksplisitkan sebagai kelas terpisah agar tidak terlihat sebagai satu sinyal berulang.

**2. EVID_FINGERPRINT — bukti ada tapi tipis.**
Hanya favicon mmh3 + NS + registrar. Framework/tema/vendor hosting tidak disebut eksplisit. Cukup untuk AUTO, tapi lemah bila ditantang "fingerprint apa yang benar-benar mengikat ke GACOR66?".

**3. LEGAL_CLAIM — klaim "Bersertifikasi" tanpa rujukan.**
Teks "Bersertifikasi Dari Tanggung Jawab Bermain" dan "18+" dikutip, tapi tidak ada tautan/lembaga sertifikasi yang dirujuk. Untuk AUTO ini terdokumentasi, namun secara substansi lemah (badge tanpa sumber). Tidak melanggar aturan, hanya klaim lemah.

**4. Bagian PAY kosong.**
Hal. 5 (Instrumen Pembayaran) menyatakan "Belum ada data instrumen pembayaran." Tidak ada item_code PAY yang diklaim, jadi **tidak mengurangi** — tapi screenshot `/deposit` disebut padahal tidak ada isinya. Pastikan tidak menimbulkan pertanyaan "kenapa halaman deposit kosong?".

**5. Integritas data pribadi — AMAN.**
Tidak ada NIK/HP mentah. Kontak yang muncul hanya `eralsadewa85@gmail.com` (kontak ketua, memang publik) dan `abuse@godaddy.com` (kontak registrar). ✅ Tidak ada pelanggaran aturan privasi.

**6. Konsistensi kecil yang bisa ditanya auditor:**
- Ringkasan menyebut "AMP /rank1/" dan "AMP ilmu-saktidisini.online", tapi tabel klaster menulis `rel=amphtml` — pastikan istilah konsisten (AMP vs rel=amphtml).
- Dua URL APK berbeda host (`dk4jo88env94i` vs `d32j6o160xr4gf` CloudFront) — pastikan keduanya memang mengarah ke file identik, atau jelaskan.
- `found_at` 2026-12-06 tapi header `Date` 05 Dec 2026 18:04 GMT (= 06 Dec 01:04 WIB) — konsisten, tidak masalah.

## Kesimpulan pra-audit
- **9 dari 10 item_code** punya bukti pendukung yang jelas di dossier.
- **Titik terlemah:** KLASTER_SIG2/KLASTER_3 berisiko dibaca sebagai sinyal tunggal karena label kelas identik untuk semua domain — perkuat dengan memisahkan kelas (redirect / APK / aset m-g.io / favicon) secara eksplisit.
- **Klaim lemah (bukan pelanggaran):** LEGAL_CLAIM (badge tanpa rujukan), EVID_FINGERPRINT (tipis).
- **Privasi:** bersih, tidak ada NIK/HP mentah.

Keputusan akhir tetap di tangan Anda sebagai peserta.
