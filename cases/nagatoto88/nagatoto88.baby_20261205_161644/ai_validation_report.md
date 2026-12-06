# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T05:36:48+07:00 WIB

# Pra-Audit Review — SUB-000007 (MEKARA)

Ringkas: sebagian besar klaim punya bukti tekstual yang bisa ditelusuri, **tapi ada 3 masalah serius** yang perlu Anda putuskan sendiri: (1) klaim `ADS_AUDIT` tidak didukung bukti (pelacak kosong), (2) `KLASTER_3` bergantung pada sinyal yang saling terkait (bukan independen), dan (3) `EVID_KEYWORD`/`EVID_FINGERPRINT` merujuk halaman 5/3 yang isinya tidak sepenuhnya cocok dengan definisi item. Detail per item di bawah.

---

## 1. Pemeriksaan per item_code

| item_code | Bukti di dossier? | Catatan |
|---|---|---|
| **EVID_BASIC** | ✅ Hal. 3 (SEC:ACTIVE) | HTTP 200, screenshot ber-timestamp, ringkasan ada. **Kuat.** |
| **EVID_ACTIVE** | ✅ Hal. 3 | Header, IP, ASN (Cloudflare), permalink arsip — semua ada. **Kuat.** |
| **EVID_KEYWORD** | ⚠️ Hal. 5 | Kata kunci (dana, deposit, gacor, rtp, slot, wd) ada di SEC:JUDOL. **Tapi** "RTP, bonus, pasaran" — kata "bonus" **tidak muncul** di kutipan verbatim; "pasaran" hanya di ringkasan, bukan di kutipan. Klaim "27+ pasaran togel" tidak didukung kutipan mentah. **Lemah sebagian.** |
| **EVID_FINGERPRINT** | ⚠️ Hal. 3 | Framework/tema/vendor **tidak disebut eksplisit** di SEC:ACTIVE. Yang ada: registrar (NameCheap), CDN (Cloudflare), favicon mmh3, NS. Tidak ada bukti "framework" atau "tema/vendor". **Klaim melebihi bukti.** |
| **LINK_ALT** | ✅ Hal. 6 | ≥2 mirror terdaftar (nagatoto88.com, pages.dev, danau.xyz). **Kuat.** |
| **KLASTER_SIG2** | ⚠️ Hal. 6 | Lihat poin 2 di bawah — sinyal "independen" diragukan. |
| **KLASTER_3** | ⚠️ Hal. 6 | Lihat poin 2. |
| **ADS_REDIRECT** | ✅ Hal. 8 | Rantai 3 hop terdokumentasi (danau.xyz → /register). ≤5 hop. **Kuat.** |
| **ADS_AUDIT** | ❌ Hal. 8 | **Tidak didukung.** Lihat poin 3. |

---

## 2. Sinyal klaster — masalah independensi (KLASTER_SIG2 & KLASTER_3)

Dossier mendaftar 4 "kelas sinyal independen" untuk setiap domain:
- `rel_canonical_nagatoto88_com`
- `livechat_tawkto_6708045eaf33b684b7505937`
- `tautan_amp_nagatoto_rank_1_dan_redirect_danau_xyz`
- `tracker_G_003626_dan_judul_dom_identik`

**Masalah:** keempatnya pada dasarnya adalah **satu sinyal yang sama** — yaitu "domain-domain ini menunjuk ke ekosistem NAGATOTO88 yang sama". Secara teknis:
- `rel_canonical` → menunjuk ke nagatoto88.com
- LiveChat ID → sama di semua domain
- Tautan AMP → menunjuk ke pages.dev
- GA G-003626 + judul identik → sama

Ini **bukan 4 kelas independen**; ini 4 manifestasi dari satu relasi (satu operator). Untuk `KLASTER_SIG2` (butuh ≥2 kelas independen) dan `KLASTER_3` (butuh ≥2 kelas sinyal per domain), **risiko tinggi dianggap "single-signal cluster"** oleh reviewer lain.

**Yang benar-benar independen dan bisa dipakai:**
- Infrastruktur DNS/NS (Cloudflare jaziel/ryleigh) — hanya untuk seed.
- Registrar (NameCheap) — hanya untuk seed.
- TLS SAN / crt.sh — hanya untuk seed (`*.nagatoto88.baby`).
- Redirect chain danau.xyz → nagatoto88.baby/register — ini sinyal **arah** yang berbeda (bukan sekadar "identik"), dan **ini yang paling kuat** untuk membuktikan relasi danau.xyz ↔ seed.

**Saran (keputusan Anda):** untuk `KLASTER_3`, minimal pastikan `danau.xyz` punya ≥2 sinyal yang benar-benar berbeda kelas — misalnya (a) redirect chain ke seed **dan** (b) LiveChat/GA yang sama. Itu sudah 2 kelas berbeda (navigasi vs identitas pelacak). Untuk `nagatoto-rank-1.pages.dev`, (a) ditautkan dari DOM seed **dan** (b) memuat tombol redirect danau.xyz — juga 2 kelas. Tapi **jangan hitung "judul identik" dan "canonical" sebagai dua kelas terpisah** — keduanya sama-sama "konten/identitas".

---

## 3. ADS_AUDIT — klaim tidak didukung (paling kritis)

Dossier SEC:ADS menulis:
```
Google Analytics / GTM   GA: G-003626 | GTM:
AdSense / Meta Pixel     AdSense: | Pixel:
```
- **GTM kosong**, **AdSense kosong**, **Pixel kosong**.
- Yang ada hanya **GA G-003626** dan **tawk.to** (LiveChat, bukan pelacak iklan).

Definisi `ADS_AUDIT` = "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored". Dengan GTM, Pixel, AdSense, dan sponsored **kosong**, klaim "lengkap" **tidak terbukti**. Yang bisa diklaim hanya "GA + affiliate (danau.xyz) + LiveChat". 

**Risiko:** reviewer bisa menolak `ADS_AUDIT` sepenuhnya, atau menurunkan ke klaim parsial. **Rekomendasi:** entah (a) tambahkan bukti GTM/Pixel yang benar-benar ada di halaman, atau (b) turunkan ekspektasi klaim menjadi "GA + affiliate" dan pastikan itu cukup menurut rubrik Anda.

---

## 4. Potensi pelanggaran aturan (data pribadi)

- **NIK/HP korban:** ✅ **Aman.** Tidak ada NIK/HP mentah di dossier. Kontak yang muncul hanya `eralsadewa85@gmail.com` (kontak ketua tim, bukan korban) dan `abuse@namecheap.com` (kontak registrar). Keduanya w
