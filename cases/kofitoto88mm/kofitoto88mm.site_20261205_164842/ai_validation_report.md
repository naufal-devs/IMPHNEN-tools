# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T02:48:48+07:00 WIB

# Pra-Audit Review — SUB-000002 (MEKARA)

## Ringkasan
Secara umum dossier **cukup kuat dan konsisten**: klaim klaster didukung tabel sinyal per-domain, ada bukti HTTP status, header, pelacak, dan rantai redirect. Namun ada **beberapa klaim yang lemah/tidak sepenuhnya didukung teks**, **satu sinyal klaster yang tampak tunggal/berulang**, dan **satu potensi pelanggaran aturan data pribadi**. Catatan: ini bukan skor final.

---

## 1. Klaim yang Didukung dengan Baik
| item_code | Status | Catatan |
|---|---|---|
| EVID_BASIC | ✅ Didukung | Hal. 5: HTTP 200, SHA-256, screenshot timestamp, DNS/NS. |
| EVID_ACTIVE | ✅ Didukung | Header lengkap, IP, ASN (Cloudflare), CF-RAY, permalink arsip. |
| EVID_KEYWORD | ✅ Didukung | Hal. 7: kata kunci (rtp, slot, togel, deposit, withdraw, qris, dll) + kutipan verbatim pasaran SGP/HK/SDY/Macau, RTP, min deposit. |
| EVID_FINGERPRINT | ✅ Didukung | Laravel, Cloudflare, NameCheap, favicon mmh3, GA/GTM/Pixel. |
| LINK_ALT | ✅ Didukung | Hal. 8: ≥2 mirror (kofitoto.work, .org, .cam, .website, dll). |
| KLASTER_SIG2 | ✅ Didukung | ≥2 kelas sinyal (tracker + canonical/redirect) per domain. |
| KLASTER_3 | ✅ Didukung | ≥3 domain dengan ≥2 kelas sinyal, dedup eTLD+1 tampak rapi. |
| KLASTER_10 | ✅ Didukung | 11 domain eTLD+1 terdaftar (≥10). |
| ADS_REDIRECT | ✅ Didukung | Hal. 11: rantai taplink.asia → 302 → mirror, ≤5 hop. |
| ADS_AUDIT | ✅ Didukung | GA/GTM/Pixel terdokumentasi. |

---

## 2. Klaim Lemah / Perlu Perhatian

### ⚠️ LEGAL_CLAIM (Hal. 11) — **lemah**
- Teks hanya memuat **klaim pemasaran** ("bandar terbaik", "enkripsi terbaru", "standar internasional").
- **Tidak ada bukti eksplisit** badge 18+, tautan ToS, atau kontak resmi yang terlihat di kutipan.
- Item menyebut "lisensi, ToS, badge 18+, kontak resmi didokumentasikan" — namun dossier **tidak mengutip** elemen-elemen itu secara verbatim.
- **Rekomendasi:** tambahkan kutipan verbatim badge 18+/ToS/kontak, atau turunkan ekspektasi klaim ini.

### ⚠️ ADS_AUDIT — **sebagian**
- Field "AdSense:" **kosong** di seksi ADS. Klaim menyebut "GA/GTM/Pixel/affiliate/sponsored" — **affiliate/sponsored tidak terbukti eksplisit** di teks (hanya tersirat dari `referral_code=csnvip`).
- **Rekomendasi:** tandai affiliate sebagai "inferred" atau tambahkan bukti.

### ⚠️ EVID_ACTIVE — **catatan kecil**
- "permalink arsip" disebut di tabel klaim, tetapi **tidak ada URL arsip (Wayback/archive.today)** yang dikutip di seksi ACTIVE. Hanya ada screenshot timestamp.
- **Rekomendasi:** cantumkan URL arsip jika memang ada; jika tidak, klaim "permalink arsip" perlu dilunakkan.

---

## 3. Sinyal Klaster Tunggal / Berulang (Risiko Over-Claim)

Tabel klaster **mengulang kelas sinyal yang sama** untuk semua domain: `tracker_ga_gtm_pixel` + `canonical_link_alternatif_dan_redirect`. Ini secara teknis memenuhi "≥2 kelas", **tetapi**:

- **`mockingbird.id`** — bukti: "HTTP 200 (nvkjb4bmvd.mockingbird.id); rel=canonical menunjuk kofitoto88.it.com". Ini **sinyal tunggal yang lemah** (subdomain acak + canonical). Tidak ada GA/GTM/Pixel yang dikutip untuk domain ini. **Risiko:** dianggap bukan anggota klaster inti.
- **`togel.software`** dan **`rumah-togel.com`** — hanya "halaman link alternatif/partner". Tidak ada bukti tracker GA/GTM/Pixel yang dikutip. **Sinyal cenderung tunggal** (hanya link/partner).
- **`kofitoto88.it.com`** — bukti hanya "302 rotasi ke mockingbird.id/clickclinic.id". `clickclinic.id` **muncul di teks tapi tidak ada di `cluster_claim`** — inkonsistensi daftar.
- **`kofitoto.blog`** — hanya 301 → kofitoto.quest. Sinyal tunggal (redirect).

**Implikasi:** Jika auditor ketat mensyaratkan **≥2 kelas sinyal independen per domain** untuk KLASTER_3/KLASTER_10, maka `mockingbird.id`, `togel.software`, `rumah-togel.com`, dan `kofitoto.blog` **berisiko gugur**. Domain inti yang solid: `kofitoto88mm.site`, `.work`, `.org`, `.cam`, `.website`, `kofitotowins.online`, `kofitoto.quest` (7 domain). Masih ≥3, tapi **KLASTER_10 bisa terancam** jika 4 domain lemah dibuang.

**Rekomendasi:** perkuat bukti tracker (GA/GTM/Pixel) untuk domain pinggiran, atau siapkan argumen bahwa "canonical + redirect" adalah dua kelas berbeda yang sah.

---

## 4. Potensi Pelanggaran Aturan (Data Pribadi)

### 🔴 **Kontak Ketua = email pribadi**
- `contact: eralsadewa85@gmail.com` — ini **email ketua tim**, bukan data korban. **Aman** menurut pernyataan integritas ("tidak ada NIK/HP korban").
- Namun pastikan email ini **memang boleh dipublikasikan** (biasanya ya untuk submission).

### 🟢 **Tidak ada NIK/HP korban mentah** — ✅
- Seksi PAY secara eksplisit menyatakan "Tidak ada nomor rekening spesifik", "Tanpa nomor VA spesifik". **Baik** — tidak ada kebocoran data pembayaran.
- **Tidak ditemukan** NIK, nomor HP, atau
