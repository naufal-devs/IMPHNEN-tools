# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T01:51:14+07:00 WIB

# Pra-Audit Review — SUB-000050 (MEKARA)

Berikut pemeriksaan per item_code terhadap bukti di dossier. Saya tidak memberi skor final; ini catatan kesiapan audit.

## Ringkasan cepat
- **Bukti kuat & konsisten:** EVID_BASIC, EVID_ACTIVE, EVID_FINGERPRINT, EVID_KEYWORD, KLASTER_SIG2, KLASTER_3, ADS_STORE, LEGAL_CLAIM.
- **Perlu perhatian / klaim lemah:** LINK_ALT, ADS_REDIRECT, ADS_AUDIT.
- **Potensi pelanggaran aturan:** tidak ada NIK/HP mentah — aman. Tapi ada beberapa catatan integritas (lihat bawah).

---

## Per item_code

**EVID_BASIC (hal. 5)** — ✅ Didukung. HTTP 200, SHA-256 body, screenshot ber-timestamp, registrar NameCheap. Cukup.

**EVID_ACTIVE (hal. 5)** — ✅ Didukung. Header respons lengkap, IP (104.21.62.22 / 172.67.218.160), NS Cloudflare lia/rene, CF-RAY. Namun **permalink arsip** disebut di dasar klaim ("permalink arsip") tetapi tidak terlihat di excerpt — pastikan ada di hal. 5.

**EVID_KEYWORD (hal. 7)** — ✅ Didukung. Kata kunci (pragmatic, qris, slot, togel, wd), kutipan verbatim judol, RTP/deposit-WD/bonus/pasaran tersirat. Kuat.

**EVID_FINGERPRINT (hal. 5)** — ✅ Didukung. Framework (Next.js via `_next/static`, `rsc`), hosting Cloudflare, registrar NameCheap, favicon mmh3, CDN databerjalan. Kuat.

**LINK_ALT (hal. 8)** — ⚠️ **Klaim lemah / perlu verifikasi.** Dasar klaim "halaman link alternatif dengan ≥2 mirror". Dossier menyebut mirror (slotunitedgames, nearshotarts, pencarimaxwin, p2q3…, cutt.ly) — tetapi **tidak jelas apakah ada halaman "Link Alternatif" khusus** atau hanya tautan tersebar di HTML seed. Mirror yang terdaftar memang ≥2, tapi bukti "halaman link alternatif" sebagai entitas perlu ditunjukkan eksplisit di hal. 8. Risiko: auditor bisa menilai ini overlap dengan KLASTER, bukan bukti halaman link-alt tersendiri.

**KLASTER_SIG2 (hal. 8)** — ✅ Didukung. ≥2 kelas sinyal independen (NS Cloudflare, GTM tracker, rel=canonical, shared CDN/APK). Kuat.

**KLASTER_3 (hal. 8)** — ✅ Didukung, tapi **catatan sinyal klaster tunggal.** Semua 6 domain berbagi **NS Cloudflare lia/rene yang sama** dan **GTM yang sama**. Ini secara teknis ≥2 kelas (NS + tracker + canonical + CDN/APK), jadi lolos. Namun waspadai: NS Cloudflare lia/rene adalah pasangan NS **umum** yang dipakai ribuan domain tak terkait — jangan jadikan NS sebagai sinyal tunggal penentu. Di sini diperkuat GTM + rel=canonical + APK, jadi aman. Pastikan dedup rapi (6 domain, tidak ada duplikat eTLD+1) — terlihat rapi.

**ADS_REDIRECT (hal. 11)** — ⚠️ **Klaim lemah.** Dasar klaim "rantai redirect iklan ke mirror (≤5 hop)". Yang terdokumentasi hanya: `cutt.ly/Official24jamSlotUnited -> 301 -> api.whatsapp.com/send`. Itu redirect ke **WhatsApp CS**, **bukan ke mirror**. "Redirect Hops Home" hanya 1 hop (200). Jadi klaim "redirect ke mirror" **tidak terbukti** — yang ada redirect ke kanal kontak. Perlu diperjelas atau turunkan ekspektasi poin.

**ADS_AUDIT (hal. 11)** — ⚠️ **Sebagian.** GTM teridentifikasi (PN3R9ZVT, TDBT8MH9), affiliate cutt.ly, promo p2q3…, vplusgames.github.io. Tapi **GA dan Meta Pixel kosong** ("GA: | Pixel:"). Dasar klaim "GA/GTM/Pixel/affiliate/sponsored" — GA & Pixel tidak terisi. Kalau rubrik mensyaratkan keempatnya lengkap, ini bisa dipotong. Minimal GTM+affiliate ada; perjelas cakupan.

**ADS_STORE (hal. 11)** — ✅ Didukung. APK langsung `Slotunited-1.4.0.8.apk` (HTTP 200, application/vnd.android.package-archive). Kuat. (Play Store tidak ada, tapi klaim "APK **atau** Play Store" — terpenuhi via APK.)

**LEGAL_CLAIM (hal. 11)** — ✅ Didukung. ToS (/help-center/terms-condition), badge PAGCOR/MGA/UKGC/BMM, "Tanggung Jawab Bermain", kontak CS. Kuat. Catatan: badge regulator **diklaim** situs, bukan diverifikasi — tapi item ini memang "klaim lisensi didokumentasikan", jadi sesuai.

---

## Catatan integritas & aturan
- **Data pribadi:** ✅ Tidak ada NIK/HP mentah. Kontak ketua (email) wajar. Bagian pembayaran sengaja tanpa nomor rekening — bagus.
- **Konsistensi timestamp:** found_at `2026-12-06T01:49:33+07:00` konsisten dengan header `Sat, 05 Dec 2026 16:17:30 GMT` (= 23:17 WIB, beda ~2,5 jam dari capture). **Cek:** screenshot diklaim captured 01:49:33 tapi header server 16:17 GMT. Selisih ini normal (header saat request vs waktu submit), tapi pastikan tidak jadi celah "timestamp tidak sinkron".
- **AI usage:** dinyatakan model wajib + verifikasi manual — sesuai. Tidak ada tanda overclaim dari AI.
- **Klaim "6 domain"** di ringkasan vs `cluster_claim` berisi **5 domain** (seed tidak dihitung). Konsisten (5 anggota + seed = 6). OK.

## Rekomendasi sebelum submit
1. **LINK_ALT:** tunjukkan eksplisit halaman/link-alt di hal. 8, atau pastikan tidak dinilai overlap dengan KLASTER.
2. **ADS_REDIRECT:** perbaiki narasi — redirect terverifikasi mengarah ke WhatsApp CS, bukan mirror. Jika rubrik minta "ke mirror", tambahkan bukti hop ke mirror atau sesuaikan klaim.
3. **ADS_AUDIT:** isi GA/P
