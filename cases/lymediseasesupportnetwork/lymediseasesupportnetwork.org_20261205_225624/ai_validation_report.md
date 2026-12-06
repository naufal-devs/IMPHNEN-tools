# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T08:17:44+07:00 WIB

# Review Pra-Audit — SUB-000021 (Tim MEKARA)

## Ringkasan
Secara umum dossier **cukup kuat dan konsisten**: 12 item_code yang diklaim semuanya punya jejak bukti di teks, klaster 9 domain non-seed terverifikasi dengan sinyal berlapis, dan tidak ada NIK/HP mentah korban. Ada beberapa catatan yang perlu diperhatikan sebelum submit final.

---

## 1. Verifikasi item_code → bukti

| item_code | Hal. | Bukti di dossier | Status |
|---|---|---|---|
| EVID_BASIC | 3 | HTTP 200, screenshot ber-timestamp, SHA-256 body, favicon mmh3 | ✅ Kuat |
| EVID_ACTIVE | 3 | Header respons lengkap (CF-RAY, Set-Cookie, alt-svc), IP A, NS, registrar | ✅ Kuat |
| EVID_KEYWORD | 4 | Kata kunci (deposit, withdraw, slot88, RTP-implisit, 18+) + kutipan verbatim | ✅ Kuat |
| EVID_FINGERPRINT | 3 | Registrar GoDaddy, NS Cloudflare, favicon hash, TLS SAN | ✅ Kuat |
| LINK_ALT | 5 | ≥2 mirror eksplisit (savedhandsfoundation/amp, gaskeun.top/re/…, s1.eventspinjudi388.top, dll.) | ✅ Kuat |
| KLASTER_SIG2 | 5 | ≥2 kelas independen (NS kembar, GA4, LiveChat, shortlink, rel=amphtml) | ✅ Kuat |
| KLASTER_3 | 5 | ≥3 domain dengan ≥2 kelas sinyal, dedup eTLD+1 rapi | ✅ Kuat |
| KLASTER_10 | 5 | 9 non-seed + seed = 10 eTLD+1 unik | ✅ Kuat (lihat catatan #2) |
| ADS_REDIRECT | 8 | Rantai siven.sh/fbjudi388 (3 hop) & /telejudi388 (2 hop) ≤5 hop | ✅ Kuat |
| ADS_AUDIT | 8 | GA4 G-140Q259PC9, LiveChat 19151518, asialc.com, shortlink afiliasi | ⚠️ Cukup (lihat #3) |
| LEGAL_CLAIM | 8 | Badge 18+, © 2021 JUDI388, klaim "nomor rekening resmi" | ⚠️ Tipis (lihat #4) |
| LEGAL_INCONSISTENT | 8 | Domain non-profit medis dipakai portal judol, tanpa badan hukum | ✅ Kuat |

---

## 2. Catatan klaim lemah / perlu penguatan

**a. KLASTER_10 — hitung ulang eTLD+1.**
Daftar cluster_claim berisi 9 entri, dan dossier menyebut "9 anggota non-seed (10 eTLD+1 unik)". Pastikan `s1.eventspinjudi388.top` dan `eventspinjudi388.top` (jika ada) tidak terhitung ganda, dan bahwa `savedhandsfoundation.org` memang eTLD+1 berbeda dari seed. **Ambang 10 tercapai hanya jika seed dihitung** — tulis eksplisit "seed + 9 = 10" agar auditor tidak menganggap kurang.

**b. ADS_AUDIT — AdSense & Meta Pixel kosong.**
Baris "AdSense: | Pixel:" kosong. Item ini mensyaratkan "GA/GTM/Pixel/affiliate/sponsored". GA4 + LiveChat + afiliasi sudah memenuhi ≥2 kelas, tapi **sebutkan eksplisit tidak ditemukan AdSense/Pixel** agar tidak terkesan data hilang. Pertimbangkan menambah bukti `sponsored`/UTM jika ada di HTML mentah.

**c. LEGAL_CLAIM — sangat tipis.**
Bukti legal yang ada hanya badge "18+", "© 2021", dan frasa "nomor rekening resmi". **Tidak ada ToS, lisensi, atau kontak resmi yang dikutip verbatim.** Item ini berkelas AUTO 2 — risiko downgrade tinggi. Rekomendasi: tambahkan kutipan footer/ToS/kontak jika ada, atau turunkan ekspektasi poin.

**d. LEGAL_INCONSISTENT — argumen inti perlu dipertegas.**
"Inkonsistensi" saat ini bersandar pada: (i) domain bernama yayasan medis dipakai judol, (ii) badge 18+ tanpa badan hukum. Ini valid tapi **lemah sebagai "lisensi palsu/entitas fiktif"**. Perkuat dengan: tidak ada halaman About/Contact legal, tidak ada nomor registrasi organisasi, atau alamat fiktif jika ada. Tanpa itu, klaim "entitas fiktif" sulit dibuktikan.

---

## 3. Sinyal klaster tunggal — periksa

- **`play2l.com`**: hanya sinyal "host banner" + NS chloe/fred (berbeda dari pasangan lain). **Tidak berbagi GA4/LiveChat/NS kembar** dengan klaster utama. Ini sinyal paling lemah — pastikan ada bukti tambahan (mis. GA4 di halaman play2l.com) atau tandai sebagai "lemah/indikatif".
- **`asialc.com`**: hanya widget livechat. Kuat karena dimuat bersama seed & AMP, tapi bukan NS/GA4. Cukup, tapi sebutkan sebagai "sinyal livechat" bukan "NS kembar".
- **`s1.eventspinjudi388.top`**: NS amanda/logan (berbeda). Kuat karena tertaut langsung di seed + nama portal JUDI388. OK.

**Rekomendasi:** buat tabel eksplisit "domain → kelas sinyal → kekuatan (kuat/sedang/lemah)" agar auditor melihat mana yang bertumpu pada satu sinyal.

---

## 4. Potensi pelanggaran aturan

- ✅ **Tidak ada NIK/HP mentah korban** — pernyataan integritas konsisten dengan isi (bagian PAY hanya menyebut "nomor rekening" tanpa nomor spesifik).
- ✅ **Tidak ada kredensial bocor** yang terpampang.
- ⚠️ **Kontak ketua** (`eralsadewa85@gmail.com`) adalah email pribadi — wajar untuk submission, bukan pelanggaran.
- ⚠️ **Timestamp 2026-12-05** — pastikan konsisten dengan waktu submit sebenarnya (bisa jadi seed event). Bukan pelanggaran, tapi cek format.
- ⚠️ **`siven.sh`** muncul sebagai shortlink tapi **tidak masuk cluster_claim** — jika dianggap anggota klaster, tambahkan; jika hanya jalur redirect, sebutkan eksplisit agar tidak dianggap lupa.

---

## 5. Konsistensi internal

- Jumlah klaster: teks "9
