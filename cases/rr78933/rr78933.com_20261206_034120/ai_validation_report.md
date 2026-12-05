# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T03:47:31+07:00 WIB

# Pra-Audit Review — SUB-000041 (Tim MEKARA)

**Catatan:** Ini bukan penilaian final. Saya hanya memeriksa apakah tiap `item_code` punya bukti pendukung di dossier, dan menandai klaim lemah / sinyal klaster tunggal / potensi pelanggaran aturan.

---

## 1. Verifikasi item_code vs bukti dossier

| item_code | Hal. | Bukti di dossier? | Status |
|---|---|---|---|
| EVID_BASIC | 4 | Screenshot ber-timestamp, URL final, SHA-256 body, header lengkap | ✅ Kuat |
| EVID_ACTIVE | 4 | Header HTTP 200, IP/ASN (Cloudflare), permalink arsip, `X-Version v109` | ✅ Kuat |
| EVID_KEYWORD | 5 | Daftar kata kunci + kutipan verbatim (slot, casino, RTP, WD, bonus) | ✅ Kuat |
| EVID_FINGERPRINT | 4 | Favicon mmh3 884716454, tenantId 6760590, registrar Dynadot, Cloudflare, R2 v109 | ✅ Kuat |
| LINK_ALT | 6 | Daftar mirror ≥2 (banyak) | ✅ Kuat |
| KLASTER_SIG2 | 6 | ≥2 kelas sinyal (favicon + tenantId + APK + rotator) | ✅ Kuat |
| KLASTER_3 | 6 | ≥3 domain dengan ≥2 kelas sinyal, dedup rapi | ✅ Kuat |
| KLASTER_10 | 6 | 22 domain eTLD+1 terverifikasi | ✅ Kuat |
| ADS_REDIRECT | 10 | **Tidak terlihat di excerpt** — hanya disebut "rantai redirect iklan ke mirror (≤5 hop)" di tabel klaim, tapi detail hop tidak muncul di potongan dossier | ⚠️ **Perlu dicek** |
| ADS_AUDIT | 10 | **Tidak terlihat di excerpt** — GA/GTM/Pixel/affiliate/sponsored tidak muncul eksplisit di teks yang diberikan | ⚠️ **Perlu dicek** |
| ADS_STORE | 10 | APK `RR789_Slots_30000035.apk` (4.09 MB) + iOS `id6781409044` (DragonTide Clash) | ✅ Kuat |
| LEGAL_CLAIM | 10 | Lisensi Curaçao GLH-OCCHKTW0666862023, RR789 N.V. reg 18662, badge 18+ | ✅ Kuat |
| LEGAL_INCONSISTENT | 10 | Klausul "hiburan semata / permainan sosial" vs klaim lisensi kasino Curaçao | ✅ Kuat (argumen jelas) |

**Ringkas:** 11 dari 13 item punya bukti eksplisit di excerpt. **ADS_REDIRECT** dan **ADS_AUDIT** hanya terdukung oleh baris tabel klaim, bukan oleh isi naratif yang terlihat. Pastikan halaman 10 memang memuat rantai hop dan daftar pelacak secara eksplisit — jika tidak, dua klaim ini berisiko ditolak.

---

## 2. Klaim lemah / sinyal klaster tunggal

- **Pola penamaan seri `rr78911`–`rr78999`** dipakai sebagai "kelas sinyal independen" di hampir semua baris. Ini **bukan sinyal independen** — ia turunan dari nama domain, bukan bukti teknis. Secara metodologis, pola nama tidak boleh dihitung sebagai kelas sinyal terpisah dari favicon/tenantId/rotator. Klaster tetap kuat karena ada favicon mmh3 + tenantId + rotator + APK, tapi **jangan mengandalkan pola nama sebagai sinyal ke-2/ke-3**.
- **`rr78933.com` (seed)** di tabel klaster: bukti konkretnya menyebut "302 rotator → c8j5/s3o1/n8h7" — bagus. Tapi pastikan screenshot 302 chain-nya benar-benar ada di hal. 4/6, bukan hanya diklaim.
- **iOS `DragonTide Clash (id6781409044)`** — nama app tidak mengandung "RR789". Ini **lemah sebagai penghubung** kecuali ada bukti eksplisit (mis. developer name, bundle ID, atau link dari halaman RR789). Di excerpt belum terlihat justifikasinya. Pertimbangkan menurunkan bobot atau menambah bukti.
- **`rr789.com` registrar GoDaddy** vs seed Dynadot — perbedaan registrar wajar, tapi jangan diklaim sebagai "sinyal kesamaan"; itu justru titik lemah jika dipakai sebagai bukti klaster.

---

## 3. Potensi pelanggaran aturan

- **Data pribadi korban:** Pernyataan integritas menyebut tidak ada NIK/HP/kredensial. Di excerpt **tidak terlihat** NIK/HP mentah — hanya email ketua tim (`eralsadewa85@gmail.com`) yang memang data kontak peserta, bukan korban. ✅ Aman, asalkan halaman 4–10 tidak menyelipkan NIK/HP di screenshot form/login.
- **Modifikasi DOM:** Diklaim "tanpa edit DOM". Screenshot promo (`/main/promo`) dan link alternatif (`/main/inicio`) perlu dipastikan bukan hasil render ulang/annotasi. ✅ Secara pernyataan aman.
- **AI usage:** Model wajib `deepseek-v4.1-flash:uncensored via Netra` — sesuai. ✅
- **Timestamp:** `found_at` 2026-12-06T03:41:20+07:00 konsisten dengan `Date: Sat, 05 Dec 2026 20:41:32 GMT` (= 03:41 WIB). ✅ Konsisten.
- **Cap klaster 20/20** diklaim — pastikan aturan milestone ACT_* memang mengizinkan cap ini; excerpt menyebut "Total Klaim 28, cap 20/20", jadi secara aritmetika konsisten.

---

## 4. Rekomendasi tindakan (untuk peserta)

1. **Lengkapi bukti ADS_REDIRECT & ADS_AUDIT di hal. 10** — tampilkan rantai hop (≤5) dan daftar pelacak (GA/GTM/Pixel/affiliate) secara eksplisit, atau turunkan klaim jika tidak ada.
2. **Hapus "pola penamaan seri" dari daftar kelas sinyal independen** — ganti dengan sinyal teknis nyata (mis. TLS SAN, header `X-R2-Path`, `api3.q-t-p-9.com`).
3. **Perkuat atau turunkan klaim iOS `DragonTide Clash`** — tambahkan bukti penghubung (developer/bundle) atau tandai sebagai sinyal sekunder.
4. **Pastikan screenshot tidak memuat
