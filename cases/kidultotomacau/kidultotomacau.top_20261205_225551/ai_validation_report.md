# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T01:01:47+07:00 WIB

# Pra-Audit Review — SUB-000020 (Tim MEKARA)

Berikut pemeriksaan per item_code terhadap ketersediaan bukti di dossier. Saya **tidak** menetapkan skor; ini hanya peta kekuatan/kelemahan bukti agar Anda bisa memutuskan.

## Ringkasan Cepat
- **Bukti kuat & terdukung:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, LINK_ALT, ADS_REDIRECT, ADS_STORE, LEGAL_CLAIM.
- **Bukti lemah / berisiko:** KLASTER_SIG2, KLASTER_3, KLASTER_10 (masalah sinyal klaster tunggal — lihat di bawah), ADS_AUDIT (field kosong).
- **Potensi pelanggaran aturan:** Tidak ada NIK/HP mentah — aman. Tapi ada **ketidaksesuaian daftar klaster** (lihat Temuan Kritis).

---

## Temuan Kritis (harus diperhatikan)

### 1. Klaster mengandalkan SATU kelas sinyal (pelanggaran semangat KLASTER_SIG2/3/10)
Di tabel klaster, **setiap** domain diberi label kelas sinyal yang **identik**: `tracker_ua_gtm_bersama, amphtml_redirect_dan_apk`. Artinya secara deklaratif Anda mengklaim ≥2 kelas independen, tetapi bukti konkret yang ditampilkan untuk mayoritas domain **hanya satu jenis**: berbagi UA-39467830-1 / GTM-KL7BC3L.

- Untuk domain seperti `activercartesim.com`, `badbatchalert.com`, `hentaitv.org`, `immortal-romance-slot.com`, `situsbandarterbaru.com`, `jepe77.lol`, `greaterpitt.com`, `edubooksrent.com`, `eaynt.org`, `drivingdirectionssingapore.com` — bukti yang ditulis **hanya "berbagi UA/GTM identik"**. Tidak ada bukti konkret kedua (mis. favicon mmh3 sama, IP/ASN sama, redirect chain, sertifikat) yang ditampilkan per domain.
- **Konsekuensi:** KLASTER_SIG2 (≥2 sinyal dari ≥2 kelas independen) secara bukti **belum terpenuhi** untuk domain-domain tersebut. Yang benar-benar punya bukti multi-kelas hanya: `kidultotomacau.top`, `kidultotomacautop.pages.dev`, `restosiomaybandung.online`, `tabelhokimaxwin.com` (ada redirect chain + APK + canonical).
- **Saran:** tambahkan bukti kelas kedua per domain (favicon mmh3, IP/ASN, TLS SAN, atau redirect) di tabel, atau turunkan klaim ke "sinyal tracker bersama" saja.

### 2. Ketidaksesuaian daftar klaster (cluster_claim vs dossier)
- `cluster_claim` di claims.json berisi **13 domain** dan **tidak memuat** `google-to-akartoto.pages.dev`, padahal domain itu **muncul di tabel klaster dossier** (baris terakhir).
- Sebaliknya, `kidultotomacautop.pages.dev` muncul **dua kali** di tabel dossier (baris ke-2 dan baris ke-5) — kemungkinan duplikasi editorial, bukan domain berbeda.
- **Risiko:** KLASTER_10 (≥10 domain terverifikasi, dedup rapi) — jika auditor menghitung dari tabel, ada domain yang tidak ada di claims.json dan ada baris duplikat. **Dedup belum "rapi"** sesuai klaim. Perlu diselaraskan.

### 3. KLASTER_10 — verifikasi ≥10 domain
Secara jumlah, daftar memang ≥10. Namun karena masalah #1 (bukti kelas kedua tidak ditampilkan per domain) dan #2 (inkonsistensi daftar), klaim "≥10 domain terverifikasi" **rapuh**. Domain yang bukti multi-kelasnya benar-benar tampil hanya ~4. Sisanya bergantung pada satu sinyal tracker.

---

## Pemeriksaan Per Item

| item_code | Status | Catatan |
|---|---|---|
| **EVID_BASIC** | ✅ Terdukung | Screenshot ber-timestamp, HTTP 200, SHA-256, favicon mmh3 ada (Hal. 5). |
| **EVID_ACTIVE** | ✅ Terdukung | Header lengkap, IP/ASN (Cloudflare), permalink arsip disebut. Kuat. |
| **EVID_KEYWORD** | ✅ Terdukung | Kata kunci judol (deposit, WD, togel, e-wallet), kutipan verbatim, RTP/deposit minimum (Hal. 6). |
| **EVID_FINGERPRINT** | ✅ Terdukung | Registrar gadomains, NS Cloudflare, x-powered-by CyberPanel-OLS, LiteSpeed, favicon mmh3 (Hal. 5). |
| **LINK_ALT** | ✅ Terdukung | ≥2 mirror terdaftar (pages.dev, restosiomaybandung, tabelhokimaxwin, dll) (Hal. 7). |
| **KLASTER_SIG2** | ⚠️ Lemah | Lihat Temuan #1 — bukti kelas kedua tidak ditampilkan per domain. |
| **KLASTER_3** | ⚠️ Lemah | Sama; hanya ~4 domain yang bukti multi-kelasnya eksplisit. |
| **KLASTER_10** | ⚠️ Berisiko | Jumlah cukup, tapi dedup tidak rapi + inkonsistensi daftar (Temuan #2). |
| **ADS_REDIRECT** | ✅ Terdukung | Rantai redirect terdokumentasi (chill.ly→301→restosiomaybandung; ln.run→301→tabelhokimaxwin), ≤5 hop (Hal. 10). |
| **ADS_AUDIT** | ⚠️ Lemah | GA/GTM ada, **tetapi AdSense dan Meta Pixel kosong** ("AdSense: | Pixel:"). Klaim "audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored" **tidak sepenuhnya terbukti** — Pixel tidak ada. Turunkan klaim atau tambahkan bukti. |
| **ADS_STORE** | ✅ Terdukung | APK `kayutogel_1_52.apk` teridentifikasi dengan URL (Hal. 10). |
| **LEGAL_CLAIM** | ✅ Terdukung | Klaim lisensi/ToS tanpa badan hukum/nomor regulator didokumentasikan (Hal. 10). |

---

## Pemeriksaan Aturan (Privasi & Integritas)
- ✅ **Tidak ada NIK/HP mentah** di dossier. Kontak yang muncul hanya `eralsadewa85@gmail.com` (
