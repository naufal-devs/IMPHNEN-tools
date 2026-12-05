# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T00:38:32+07:00 WIB

# Pra-Audit Review — SUB-000013 (Tim MEKARA)

## Ringkasan
Secara umum dossier ini **kuat dan konsisten**: klaim terstruktur cocok dengan narasi, ada bukti konkret (header, DNS, APK, GA ID, rel=canonical/amphtml), dan integritas data pribadi terjaga. Berikut temuan per item dan catatan risiko.

---

## Pemeriksaan per item_code

| item_code | Bukti di dossier | Status |
|---|---|---|
| EVID_BASIC | Hal. 5: HTTP 200, SHA-256, screenshot ber-timestamp | ✅ Didukung |
| EVID_ACTIVE | Hal. 5: header lengkap, IP, NS, CF-RAY, registrar | ✅ Didukung |
| EVID_KEYWORD | Hal. 7: judul, kata kunci (deposit/gacor/maxwin/slot/togel), kutipan verbatim | ✅ Didukung |
| EVID_FINGERPRINT | Hal. 5: Cloudflare, NameSilo, favicon mmh3, GA ID | ✅ Didukung |
| LINK_ALT | Hal. 8: ≥2 mirror (8 domain terdaftar) | ✅ Didukung |
| KLASTER_SIG2 | Hal. 8: sinyal dari ≥2 kelas (tracker/APK + canonical/amphtml) | ⚠️ Lihat catatan A |
| KLASTER_3 | Hal. 8: ≥3 domain dengan ≥2 kelas sinyal | ⚠️ Lihat catatan A |
| ADS_AUDIT | Hal. 11: GA, GTM, AdSense, Pixel, affiliate (condraserdicals, suhuklik) | ✅ Didukung |
| ADS_STORE | Hal. 11: 2 APK CloudFront + halaman download-playstore | ✅ Didukung |
| LEGAL_CLAIM | Hal. 11: badge 18+, copyright, pernyataan umur | ✅ Didukung |

---

## Catatan & Peringatan

### A. Klaster — sinyal "kelas independen" berpotensi lemah (prioritas)
Dossier mendaftarkan **dua kelas sinyal** untuk semua domain anggota:
1. `content_tracker_dan_apk_cloudfront`
2. `canonical_amphtml_dan_mirror_citibet88`

Masalahnya: **kedua kelas ini pada praktiknya bertumpu pada artefak yang sama** (GA ID `G-T9MGEMJYS7`, APK CloudFront identik, dan rel=canonical/amphtml antar-domain). Untuk KLASTER_SIG2/KLASTER_3, auditor biasanya menuntut sinyal dari **kelas yang benar-benar ortogonal** (mis. tracker ≠ canonical ≠ DNS/registrar ≠ favicon mmh3 ≠ TLS SAN). Di sini:
- `citibet88sui.site` dan `citibet88xpg.online` berbagi GA + APK identik → kuat, tapi masih "satu keluarga bukti".
- Domain seperti `rtp-citibet88.online` dan `vpn88.online` dibuktikan lewat **embed GIF / redirector** — ini sinyal lebih lemah (bisa jadi sekadar tautan afiliasi, bukan kepemilikan).
- **Tidak ada bukti registrar/NS/favicon mmh3 bersama** yang ditampilkan untuk domain anggota (hanya seed). Favicon mmh3 `1615184236` hanya untuk seed.

**Rekomendasi:** tambahkan minimal satu kelas sinyal keras yang independen untuk domain anggota (mis. NS Cloudflare yang sama, favicon mmh3 identik, atau TLS SAN yang menyebut beberapa domain), atau turunkan ekspektasi KLASTER_3 jika hanya mengandalkan canonical/amphtml.

### B. Klaim klaster vs daftar domain
`cluster_claim` berisi **7 domain** (tanpa seed), sedangkan narasi menyebut "klaster aktif berisi **8 domain eTLD+1**" (seed + 7). Konsisten secara hitungan, **tetapi**:
- `citibet88.download-playstore.com` adalah **subdomain** dari `download-playstore.com` — pastikan eTLD+1-nya memang dihitung sebagai domain anggota tersendiri, bukan bagian dari domain pihak ketiga (Play Store-like). Ini bisa diperdebatkan auditor.
- `vpn88.online` dan `rtp-citibet88.online` dibuktikan lewat embed/redirect — **klaim keanggotaan klaster lemah**; sebaiknya diberi label "tertaut (linked)" vs "anggota terverifikasi".

### C. ADS_AUDIT — beberapa field kosong
Di Hal. 11: `GTM:` kosong, `AdSense:` kosong, `Pixel:` kosong. Ini **bukan pelanggaran** (memang tidak ada), tapi pastikan format audit mengizinkan nilai kosong secara eksplisit ("tidak ditemukan") agar tidak dianggap bukti hilang. GA + affiliate tracker sudah cukup untuk klaim ini.

### D. LEGAL_CLAIM — bukti tipis tapi sah
Hanya badge 18+, copyright, dan pernyataan umur. **Tidak ada** halaman ToS/Privacy terpisah atau nomor lisensi. Untuk kelas AUTO 2 ini masih bisa diterima, tapi jika rubric menuntut "kontak resmi" — dossier **tidak menampilkan email/ kontak resmi situs** (hanya `abuse@namesilo.com` milik registrar, bukan situs). Pertimbangkan menurunkan ekspektasi atau menambah bukti kontak.

### E. Integritas data pribadi — AMAN ✅
Pernyataan integritas menyebut tidak ada NIK/HP/kredensial. Di seluruh dossier **tidak ditemukan** NIK 16 digit, nomor HP, atau data rekening (Hal. 5 bahkan menegaskan "tidak ada nomor rekening atau nama pemilik"). **Tidak ada pelanggaran.**

### F. Catatan kecil lain
- **Timestamp**: `found_at` 2026-12-06T00:34:02+07:00, tapi header `Date` server = `Sat, 05 Dec 2026 17:18:51 GMT` (= 06 Des 00:18 WIB). Selisih ~15 menit — wajar (waktu capture vs waktu temuan), tapi pastikan tidak diklaim "identik".
- **Baseline** di Hal. 7 menyebut waktu "5 Des 2026 pukul 20:27 WIB" — berbeda dari `found_at`. Konsistenkan narasi waktu agar tidak dipertanyakan.
- **Redirect Hops** hanya berisi 1 hop (200) — klaim "redirect" di judul bagian agak berlebihan; tidak masalah untuk skor, tapi jangan diklaim sebagai bukti redirect chain.
- **AI disclosure** jelas dan sesuai (model wajib disebut). ✅

---

## Kesimpulan Pra-Audit
- **Tidak ada klaim tanpa dukungan te
