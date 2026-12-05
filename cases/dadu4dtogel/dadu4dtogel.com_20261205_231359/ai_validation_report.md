# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T01:35:19+07:00 WIB

# Pra-Audit Review — SUB-000046 (MEKARA)

Ringkas: struktur dossier rapi dan sebagian besar klaim punya jejak bukti. Namun ada **beberapa klaim yang buktinya tipis/tidak eksplisit** dan **satu potensi masalah konsistensi klaster**. Berikut per item.

---

## 1. Klaim yang buktinya LEMAH / tidak eksplisit di dossier

| item_code | Status | Catatan |
|---|---|---|
| **EVID_FINGERPRINT** (Hal. 5) | ⚠️ Lemah | Dossier menyebut "Favicon mmh3" **tanpa nilai hash** di bagian ACTIVE. Nilai `favicon sha256 2c17b1f553a9` baru muncul di tabel klaster (Hal. 7), bukan Hal. 5. Pastikan Hal. 5 benar-benar memuat framework/tema/vendor/hosting/registrar/CDN secara eksplisit. Registrar (NameCheap) & CDN (Cloudflare) ada; **framework/tema/vendor tidak disebut eksplisit** — hanya "mesin Pay4D" di ringkasan. Perkuat. |
| **EVID_KEYWORD** (Hal. 6) | ✅ Cukup | Kata kunci + kutipan verbatim + judul ada. Kuat. |
| **PAY_BANK** (Hal. 9) | ⚠️ Lemah untuk kelas SEMI | Kelas **SEMI** menuntut **bank, nomor rekening, dan nama pemilik terpampang**. Dossier hanya menampilkan **daftar pilihan bank** (BCA, Mandiri, …) di formulir pendaftaran — **tidak ada nomor rekening maupun nama pemilik** yang dikutip verbatim. Ini risiko besar: bisa dibaca sebagai sekadar daftar kanal, bukan bukti rekening deposit. Perlu kutipan nomor + atas nama. |
| **PAY_EWALLET** (Hal. 9) | ⚠️ Lemah (sama) | Kelas SEMI menuntut "e-wallet **dan nama** terpampang". Dossier hanya menyebut DANA/OVO/GOPAY/LinkAja + skrip QRIS. **Nama pemilik e-wallet tidak dikutip.** Perkuat dengan kutipan nama akun. |
| **ADS_AUDIT** (Hal. 10) | ⚠️ Parsial | Klaim menuntut "GA/GTM/Pixel/**affiliate/sponsored**". Dossier punya GTM + Pixel + telegram/kliksafe, tapi **GA dan AdSense kosong** ("GA: | AdSense:"). Kalau rubrik menuntut keempatnya lengkap, ini bisa gugur. Klarifikasi cakupan minimum. |
| **ADS_STORE** (Hal. 10) | ✅ Cukup | APK Dadu4D.apk dengan ukuran byte terdokumentasi. Kuat. |
| **LEGAL_CLAIM** (Hal. 10) | ✅ Cukup | Footer, PERATURAN, KEBIJAKAN PRIVASI, PERSETUJUAN COOKIES + catatan tidak ada badan hukum/nomor lisensi. Sesuai definisi "didokumentasikan". |

---

## 2. Sinyal klaster — peringatan "klaster tunggal"

Ini poin paling penting. Tabel klaster (Hal. 7) **mengulang 4 kelas sinyal yang sama untuk SEMUA domain anggota**:

- `livechat_12401304_dan_telegram_dadu4dofficial`
- `ns_cloudflare_darl_rosa_dan_favicon_4621521855bf`
- `http_301_mirror_redirect_chain`
- `brand_dom_judul_identik_dadu4d_pay4d`

**Masalah:** keempat "kelas" ini sebenarnya **sangat berkorelasi** — LiveChat ID, favicon, NS Cloudflare, dan judul brand semuanya bisa berasal dari **satu sumber konfigurasi yang sama** (template Pay4D / operator yang sama). Untuk **KLASTER_SIG2** (butuh ≥2 kelas **independen**) dan **KLASTER_3** (≥3 domain dengan ≥2 kelas), auditor bisa berargumen ini **bukan sinyal independen** melainkan satu sinyal "operator sama" yang dipecah.

**Yang memperkuat (dan sebaiknya ditonjolkan):**
- **Rantai redirect 301 nyata** (dadu4d.org → dadu4dtotomacau.com → dadu4dtogel.com; kliksafe.org/dadu4d → dadu4dtogel.com) — ini bukti relasional kuat dan **independen** dari favicon/NS.
- **Hosting APK** di solusidadu4d.com yang ditautkan langsung dari seed — bukti relasional konkret.
- **TLS SAN** `*.dadu4dtogel.com` — tapi ini hanya membuktikan seed, bukan anggota klaster.

**Rekomendasi:** untuk KLASTER_SIG2/KLASTER_3, tonjolkan **redirect chain + tautan APK + tautan antar-domain** sebagai kelas sinyal yang benar-benar berbeda dari "favicon/NS/LiveChat". Kalau tidak, klaim klaster berisiko dinilai **single-cluster signal**.

**Catatan konsistensi klaster:** `cluster_claim` berisi **8 domain**, sedangkan ringkasan menyebut "minimal 9 domain". `rtp-dadu4d55.site` muncul di rantai redirect (Hal. 7 & 10) tapi **tidak masuk cluster_claim**. Selisih angka 8 vs 9 dan domain yang hilang ini perlu diselaraskan — auditor akan menandai inkonsistensi.

---

## 3. Potensi pelanggaran aturan (data pribadi)

- ✅ **Tidak ada NIK/HP korban** yang bocor. Kontak yang tampil hanya `eralsadewa85@gmail.com` (kontak ketua tim) dan `abuse@namecheap.com` (kontak registrar) — keduanya wajar.
- ✅ Pernyataan integritas sudah menyebut eksplisit "tidak ada NIK/HP/kredensial".
- ⚠️ **Catatan kecil:** `PHPSESSID` dan `__cf_bm` cookie terpampang di header (Hal. 5). Ini bukan data pribadi, tapi kalau mau bersih, bisa disebut sebagai cookie sesi anonim. Tidak masalah.

---

## 4. Hal lain yang perlu dicek peserta

- **EVID_ACTIVE (Hal. 5):** klaim menyebut "permalink arsip". Dossier menampilkan header, IP, ASN, screenshot — tapi **permalink arsip (mis. Wayback/arsip) tidak terlihat eksplisit**. Pastikan ada.
- **ADS_REDIRECT (Hal. 10):** klaim "≤5 hop". Rantai terpanjang `rtp
