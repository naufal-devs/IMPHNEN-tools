# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T02:02:44+07:00 WIB

# Pra-Audit Review — SUB-000006 (MEKARA)

Ringkas: klaim inti (EVID_*, LINK_ALT, ADS_*) **cukup didukung** oleh teks dossier. Namun ada **beberapa kelemahan struktural** pada klaim klaster (KLASTER_SIG2/KLASTER_3) dan **satu potensi masalah konsistensi** yang perlu Anda putuskan sendiri. Saya tidak memberi skor final.

---

## 1. Verifikasi per item_code terhadap dossier

| item_code | Bukti di dossier | Status |
|---|---|---|
| EVID_BASIC | Hal. 3: URL final, HTTP 200, SHA-256 body, screenshot ber-timestamp | ✅ Didukung |
| EVID_ACTIVE | Hal. 3: header respons (IIS/ASP.NET), IP 16.79.49.221, registrar GoDaddy | ✅ Didukung (catatan: **ASN tidak eksplisit** — hanya "AWS" disebut naratif, tidak ada nomor ASN) |
| EVID_FINGERPRINT | Hal. 3: favicon mmh3, Server header, X-Powered-By, registrar | ✅ Didukung (tema/vendor/CDN disebut naratif tapi tidak semua terverifikasi eksplisit) |
| LINK_ALT | Hal. 5: daftar mirror (a.acep777, g.acewin1888, d.aceparty888, web.aceparty55, APK) | ✅ Didukung (≥2 mirror terpenuhi) |
| KLASTER_SIG2 | Hal. 5: tabel kelas sinyal | ⚠️ **Lihat §2 — masalah independensi** |
| KLASTER_3 | Hal. 5: 4 domain anggota | ⚠️ **Lihat §2 — masalah independensi & dedup** |
| ADS_REDIRECT | Hal. 7: rantai redirect 2 hop (302→200) terdokumentasi | ✅ Didukung (≤5 hop) |
| ADS_STORE | Hal. 7: URL APK langsung + ukuran byte + Last-Modified | ✅ Didukung (APK teridentifikasi; **bukan** Play Store listing — pastikan aturan menerima APK direct-download) |

---

## 2. Kelemahan utama: sinyal klaster tidak benar-benar independen

Ini poin paling penting. Untuk **KLASTER_SIG2** (butuh ≥2 sinyal dari ≥2 **kelas independen**) dan **KLASTER_3** (butuh ≥3 domain dengan ≥2 kelas sinyal), dossier mendaftar 4 "kelas sinyal" untuk **setiap** domain:

1. `tls_san_sertifikat_bersama`
2. `shared_origin_ip_aws_16_79_49_221`
3. `http_302_redirect_ke_g_acewin1888_dan_livechat`
4. `distribusi_apk_aceparty_v103002_dan_portal_web_aceparty55`

**Masalah:** keempat "kelas" ini pada praktiknya **berasal dari satu sumber observasi yang sama** (satu sertifikat TLS, satu IP, satu rantai redirect, satu bundle APK). Secara teknis:

- **TLS SAN + shared IP** sering dianggap **satu kelas** (infrastruktur hosting/sertifikat), bukan dua.
- **Redirect 302** dan **distribusi APK/portal** adalah **konsekuensi** dari domain yang sama menunjuk ke ekosistem yang sama — bukan sinyal independen yang mengonfirmasi satu sama lain.

Jika auditor ketat menggabungkan ini menjadi **1–2 kelas**, maka:
- **KLASTER_SIG2** bisa gagal ambang "≥2 kelas independen".
- **KLASTER_3** bisa gagal ambang "≥2 kelas sinyal" per domain.

**Rekomendasi (keputusan Anda):** perkuat dengan sinyal yang benar-benar beda kelas, misalnya:
- **Konten/teks** (kata kunci judol verbatim — sudah ada di Hal. 3, tapi tidak dipakai sebagai sinyal klaster).
- **Registrar/RDAP** (GoDaddy) sebagai kelas registrasi.
- **Favicon mmh3** sebagai kelas fingerprint.
- **LiveChat ID** (`direct.lc.chat/19291165/`) sebagai kelas pihak-ketiga — ini sinyal kuat dan relatif independen; sayangnya hanya muncul di naratif, tidak di tabel kelas.

---

## 3. Klaim klaster vs. isi tabel — ketidaksesuaian

`cluster_claim` di JSON berisi: `d.aceparty888.com, dl.acepartyapp.com, g.acewin1888.com, web.aceparty55.com`.

Tapi tabel Hal. 5 juga memuat **`a.acep777.com`** (seed) sebagai anggota klaster. Ini **tidak konsisten**:
- Apakah seed dihitung sebagai anggota klaster atau tidak? Jika ya, `cluster_claim` kurang satu entri.
- Jika seed **tidak** dihitung (karena dia adalah subjek, bukan anggota), maka tabel perlu diberi catatan eksplisit agar auditor tidak menganggapnya duplikasi/inkonsistensi.

**Dedup:** `a.aceparty888.com … e.aceparty888.com` disebut di TLS SAN tapi hanya `d.` yang masuk `cluster_claim`. Pastikan aturan dedup (eTLD+1) Anda jelas — `aceparty888.com` adalah satu eTLD+1, jadi memasukkan hanya `d.` sebagai wakil bisa dibenarkan, **tapi harus dinyatakan eksplisit** di dossier.

---

## 4. Potensi pelanggaran aturan privasi

Pernyataan integritas di Hal. 1 menyatakan: *"Tidak ada data pribadi korban (NIK/HP/kredensial) di luar informasi yang memang terpampang publik."*

**Cek teks dossier:** Saya **tidak menemukan** NIK, nomor HP, atau kredensial mentah di excerpt. Yang ada hanya:
- `eralsadewa85@gmail.com` — ini **email ketua tim**, bukan korban. ✅ Aman.
- `abuse@godaddy.com` — email registrar. ✅ Aman.

**Kesimpulan:** tidak ada pelanggaran privasi terdeteksi pada excerpt. Namun excerpt mungkin tidak memuat seluruh dossier — **verifikasi manual** bahwa halaman screenshot (Hal. 3, 5, 7) tidak menampilkan NIK/HP di area form deposit/registrasi.

---

## 5. Catatan lain yang perlu Anda putuskan

- **ASN tidak eksplisit.** EVID_ACTIVE menyebut "ASN" di dasar klaim, tapi dossier hanya menulis "IP AWS 16.79.49.221" tanpa nomor ASN. Jika aturan mensyaratkan ASN eksplisit, tambahkan (mis. AS16509 untuk AWS) atau turunkan klaim.
- **"Play Store listing" vs
