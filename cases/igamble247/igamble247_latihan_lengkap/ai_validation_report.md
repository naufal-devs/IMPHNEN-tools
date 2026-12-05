# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T02:33:20+07:00 WIB

# Pra-Audit Review — SUB-000001 (Tim MEKARA)

## Ringkasan
Secara umum dossier **cukup kuat dan konsisten** dengan claims.json. Semua 12 item_code yang diklaim memiliki jejak bukti di halaman yang dirujuk. Namun ada **beberapa catatan penting** yang perlu peserta perhatikan sebelum submit final. Saya tidak memberi skor — hanya menandai risiko.

---

## Pemeriksaan per item_code

| item_code | Hal. | Status bukti di dossier | Catatan |
|---|---|---|---|
| EVID_BASIC | 5 | ✅ Ada (HTTP 200, screenshot timestamp, SHA-256, favicon) | Kuat |
| EVID_ACTIVE | 5 | ✅ Ada (header, IP, ASN/Cloudflare, registrar) | Kuat |
| EVID_KEYWORD | 7 | ✅ Ada (kata kunci + kutipan verbatim judol) | Kuat |
| EVID_FINGERPRINT | 5 | ✅ Ada (Laravel+Vite+Alpine, Cloudflare, NameCheap) | Kuat |
| LINK_ALT | 8 | ✅ Ada (≥2 mirror: shortku.id, igamble.top, dll.) | Kuat |
| KLASTER_SIG2 | 8 | ⚠️ **Perlu perhatian** | Lihat catatan #1 |
| KLASTER_3 | 8 | ⚠️ **Perlu perhatian** | Lihat catatan #1 |
| KLASTER_10 | 8 | ⚠️ **Perlu perhatian** | Lihat catatan #1 |
| ADS_REDIRECT | 11 | ⚠️ **Bukti tipis** | Lihat catatan #2 |
| ADS_AUDIT | 11 | ✅ Ada (GA/GTM/Pixel/affiliate) | Kuat |
| ADS_STORE | 11 | ✅ Ada (APK + Play Store com.vind.app) | Kuat |
| LEGAL_CLAIM | 11 | ⚠️ **Bukti tidak terlihat di excerpt** | Lihat catatan #3 |

---

## Catatan Kritis

### 1. 🔴 Klaster — sinyal "independen" berpotensi tidak independen
Klaim KLASTER_SIG2/3/10 mensyaratkan **≥2 kelas sinyal independen**. Namun di tabel klaster, **hampir semua domain** memakai kelas sinyal yang **identik**: `tracker_ga_gtm_pixel`, `canonical_amphtml_dan_redirect`, `apk_dan_playstore`. 

- GA `G-7TZBKCJMJQ`, GTM `M2Q3J6GK`, Pixel `893514473113616` **sama persis** di semua domain → ini **satu kelas sinyal (tracker)**, bukan tiga.
- `canonical → igamble.top` juga **satu kelas**.
- APK `igamble247-v2.apk` **satu kelas**.

Artinya secara teknis ada 3 kelas berbeda (tracker, canonical, APK), jadi **secara definisi lolos** — tapi **semua domain berbagi sinyal yang sama**, sehingga kekuatan "independensi" lemah. **Risiko:** auditor bisa berargumen ini satu ekosistem tunggal, bukan 10 entitas independen. **Saran:** tambahkan sinyal yang benar-benar berbeda per domain (mis. WHOIS/RDAP registrar berbeda, IP/ASN berbeda, TLS cert berbeda, atau konten unik per domain) untuk memperkuat KLASTER_10.

### 2. 🟠 ADS_REDIRECT — rantai redirect tidak terdokumentasi eksplisit
Klaim: "Rantai redirect iklan ke mirror terdokumentasi (≤5 hop)". Di excerpt hanya terlihat `shortku.id/igamble247-gg -> 302` dan `igamble.top -> 302 -> igm247king.link`. **Tidak ada tabel hop-by-hop yang eksplisit** (URL awal → hop 1 → hop 2 → ... → mirror final) di halaman 11. **Saran:** pastikan halaman 11 memuat rantai redirect lengkap dengan status code per hop, agar klaim tidak dianggap lemah.

### 3. 🟠 LEGAL_CLAIM — bukti tidak muncul di excerpt
Klaim: "Klaim lisensi, ToS, badge 18+, kontak resmi didokumentasikan". Di excerpt halaman 11 **tidak terlihat** kutipan lisensi/ToS/badge 18+. Yang ada hanya © 2014–2026 dan daftar bank. **Saran:** pastikan halaman 11 benar-benar memuat screenshot/kutipan: (a) klaim lisensi (mis. "licensed by..."), (b) link ToS/Privacy, (c) badge 18+, (d) kontak resmi (email/WA/LiveChat). Jika tidak ada, klaim ini **berisiko ditolak**.

### 4. 🟡 Ketidaksesuaian kecil: jumlah domain klaster
- `cluster_claim` di JSON berisi **9 domain**.
- Dossier menyebut "**10 domain eTLD+1**" dan KLASTER_10 mensyaratkan ≥10.
- Tabel klaster di excerpt menampilkan **10 baris** (termasuk seed `igamble247game.cc`).

**Risiko:** jika `cluster_claim` dianggap sebagai daftar final, hanya 9 → **KLASTER_10 bisa gugur**. **Saran:** pastikan `cluster_claim` memuat **semua 10 domain termasuk seed**, atau jelaskan eksplisit bahwa seed dihitung terpisah. Ini isu administratif yang mudah diperbaiki tapi fatal jika lolos.

### 5. 🟡 Potensi pelanggaran privasi — **AMAN**
Pernyataan integritas menyebut tidak ada NIK/HP/kredensial. Di excerpt:
- Halaman deposit: "Tidak ada nomor rekening di teks" ✅
- Kontak ketua `eralsadewa85@gmail.com` — ini **kontak peserta**, bukan korban ✅
- Tidak ada NIK/HP terlihat ✅

**Status: tidak ada pelanggaran privasi terdeteksi.** Namun pastikan screenshot halaman 5/7/8/11 **tidak menampilkan** nomor HP CS, NIK di form, atau email pribadi user yang login.

### 6. 🟡 Catatan teknis kecil
- `found_at` = 2026-12-06, header `Date` = 2026-12-05 17:08 GMT (= 2026-12-06 00:08 WIB). **Selisih ~2,5 jam** dari timestamp klaim (02:30 WIB). Bukan pelanggaran, tapi pastikan screenshot timestamp konsisten dengan waktu capture sebenarnya.
- `crt.sh` disebut di tools tapi **hasil query crt.sh tidak ditampilkan** di excerpt (hanya "crt.sh:" kosong). **Saran:** lampirkan output
