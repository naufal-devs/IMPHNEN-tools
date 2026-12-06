# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T07:19:53+07:00 WIB

# Review Pra-Audit — SUB-000051 (MEKARA)

## 1. Verifikasi item_code → bukti dossier

| item_code | Hal. | Bukti di dossier | Status |
|---|---|---|---|
| EVID_BASIC | 4 | HTTP 200, screenshot ber-timestamp, SHA-256 body, judul | ✅ Kuat |
| EVID_ACTIVE | 4 | Header respons, IP A, NS Cloudflare, registrar, favicon mmh3 | ✅ Kuat |
| EVID_KEYWORD | 5 | Daftar kata kunci + kutipan verbatim (RTP 98%, deposit/WD, bonus) | ✅ Kuat |
| EVID_FINGERPRINT | 4 | Registrar, NS, CDN, favicon; **tema/vendor framework tidak eksplisit** | ⚠️ Cukup — lihat catatan |
| LINK_ALT | 6 | ≥2 mirror (stsynplay, ebklp12345, mpmeraung, 8pbvlfz2, dst.) | ✅ Kuat |
| KLASTER_SIG2 | 6 | ≥2 kelas sinyal (canonical/amphtml, shortlink, shared asset, registrar) | ✅ Kuat |
| KLASTER_3 | 6 | 8 domain anggota, tiap baris punya ≥2 kelas sinyal | ✅ Kuat |
| ADS_REDIRECT | 9 | 4 rantai redirect terdokumentasi, semua 2 hop (≤5) | ✅ Kuat |
| ADS_AUDIT | 9 | GA `G-TDHCZ7P63Q`; **GTM kosong, AdSense kosong, Pixel kosong** | ⚠️ Lemah — lihat catatan |
| ADS_STORE | 9 | APK `apk.spvbo.com/stasiunplay.apk` HTTP 200, 5.064.887 byte | ✅ Kuat |
| LEGAL_CLAIM | 9 | Klaim PAGCOR + BMM testlabs dikutip | ✅ Kuat |
| LEGAL_INCONSISTENT | 9 | Klaim lisensi tanpa badan hukum/nomor lisensi sah | ✅ Kuat (semi) |

**Kesimpulan:** 10/12 klaim punya bukti memadai; 2 klaim perlu penguatan (EVID_FINGERPRINT, ADS_AUDIT).

---

## 2. Klaim lemah / perlu diperkuat

**a) ADS_AUDIT (Hal. 9) — paling rawan.**
Item ini menuntut "GA/GTM/Pixel/affiliate/sponsored". Dossier hanya mengisi **GA** (`G-TDHCZ7P63Q`) dan **affiliate** (`go.onelink.fit`). Kolom **GTM, AdSense, dan Meta Pixel kosong**. Jika rubrik mensyaratkan minimal 3 dari 5 komponen, klaim ini bisa gugur. Saran: pastikan minimal GTM atau Pixel benar-benar terverifikasi di DOM, atau turunkan ekspektasi poin.

**b) EVID_FINGERPRINT (Hal. 4).**
Rubrik menyebut "framework, tema/vendor, hosting, registrar, CDN". Dossier kuat pada hosting/registrar/CDN/favicon, tetapi **framework/tema/vendor tidak disebut eksplisit** (hanya tersirat dari aset). Tambahkan bukti teknis (mis. generator meta, path tema, atau signature vendor) agar tidak dianggap klaim berlebih.

**c) LEGAL_INCONSISTENT (Hal. 9).**
Sudah memadai, tetapi bukti "entitas/alamat fiktif" belum ditunjukkan — yang ada hanya "tanpa nomor lisensi sah". Cukup untuk inkonsistensi lisensi, namun jangan mengklaim lebih dari yang terbukti.

---

## 3. Sinyal klaster tunggal?

**Tidak ditemukan klaster tunggal yang rapuh.** Setiap domain anggota punya ≥2 kelas sinyal independen (canonical/amphtml, shortlink, shared asset host, registrar konsisten). Namun ada **satu kelemahan struktural**: kelas sinyal "registrar_konsisten_namecheap" dan "shared_asset_host" dipakai berulang untuk **semua** domain — pastikan auditor tidak menganggapnya sebagai satu kelas yang sama (bukan sinyal independen ganda). Sinyal paling kuat dan paling independen adalah **rel=canonical / rel=amphtml / redirect 302** — itu yang sebaiknya ditonjolkan.

Catatan kecil: `go.onelink.fit` adalah **shortlink pihak ketiga**, bukan domain anggota klaster — sudah benar tidak dimasukkan ke `cluster_claim`. Konsisten.

---

## 4. Potensi pelanggaran aturan (data pribadi)

- **Tidak ada NIK/HP korban mentah** yang tercantum. ✅
- **Kontak ketua** `eralsadewa85@gmail.com` adalah email tim (boleh, memang field wajib).
- **Tidak ada nomor rekening spesifik** — dossier secara eksplisit menyatakan "tidak ada nomor rekening spesifik dalam teks". ✅ Bagus, menghindari kebocoran.
- **Tidak ada kredensial/telepon** yang bocor. ✅

**Satu hal yang perlu diperhatikan:** kutipan verbatim menyebut "minimal deposit Rp.10.000" dan "withdraw Rp25.000" — ini informasi publik situs, aman. Tidak ada data pribadi.

---

## 5. Konsistensi internal dossier

- `cluster_claim` berisi **8 domain** + seed = 9 eTLD+1 → cocok dengan narasi "8 domain anggota non-seed (total 9 eTLD+1)". ✅
- `found_at` konsisten di header, JSON, dan screenshot (2026-12-05T23:18:01+07:00). ✅
- `tools_used` (dnspython, headless-chromium, python-requests, rdap.org) konsisten dengan metode pasif yang diklaim. ✅
- `ai_used` sesuai instruksi model wajib. ✅
- **Catatan:** Bagian `[SEC:ACTION]` terpotong ("domain mengem...") — pastikan tidak ada klaim tiket abuse yang menggantung; dossier menyatakan "belum ada tindakan", jadi aman, tapi rapikan agar tidak terkesan tidak lengkap.

---

## Ringkasan Tindakan yang Disarankan (untuk peserta)

1. **Perkuat ADS_AUDIT** — isi minimal GTM atau Meta Pixel, atau sesuaikan klaim.
2. **Lengkapi EVID_FINGERPRINT** — sebutkan framework/tema/vendor secara eksplisit.
3. **Pertajam LEGAL_INCONSISTENT** — bedakan bukti "lisensi tanpa nomor" vs "entitas fiktif".
4. **Rapikan potongan `[SEC:ACTION]`** agar dossier tidak terlihat terputus.
5. Pertahankan disiplin data
