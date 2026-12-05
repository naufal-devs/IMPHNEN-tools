# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T01:57:58+07:00 WIB

# Pra-Audit Review — SUB-000018 (MEKARA)

Berikut temuan saya per item_code terhadap dossier. Saya tidak memberi skor final; ini hanya peta kekuatan/kelemahan bukti.

## Ringkasan cepat
- **Bukti kuat & konsisten:** EVID_BASIC, EVID_ACTIVE, EVID_FINGERPRINT, EVID_KEYWORD, LINK_ALT, KLASTER_SIG2, KLASTER_3, KLASTER_10, ADS_REDIRECT, ADS_STORE.
- **Perlu perhatian / klaim lemah:** ADS_AUDIT, LEGAL_CLAIM.
- **Potensi pelanggaran aturan:** tidak ada NIK/HP mentah — aman. Tapi ada beberapa inkonsistensi angka yang bisa memicu pertanyaan auditor.

---

## Per item_code

**EVID_BASIC (hal. 5)** — ✅ Didukung. HTTP 200, screenshot ber-timestamp, SHA-256, registrar, NS, favicon mmh3. Lengkap.

**EVID_ACTIVE (hal. 5)** — ✅ Didukung. Header respons, IP A, ASN (Cloudflare), permalink arsip. Catatan: "ASN" disebut di tabel klaim tapi di teks hanya ada IP/NS/CF-RAY — pastikan halaman 5 memang memuat ASN eksplisit, bukan hanya inferensi Cloudflare.

**EVID_KEYWORD (hal. 6)** — ✅ Didukung. Kutipan verbatim memuat deposit/WD, QRIS, RTP, slot, maxwin, togel, live casino. Kuat.

**EVID_FINGERPRINT (hal. 5)** — ✅ Didukung. Registrar Dynadot, NS Cloudflare mimi/yevgen, favicon mmh3, GA G-0LSM1YJSPZ, template plazait, CDN robotassets. Kuat.

**LINK_ALT (hal. 7)** — ✅ Didukung. ≥2 mirror terdaftar (harta138royal, harta138naga, shortlink, whooo.sh, moveurls). Memenuhi ambang.

**KLASTER_SIG2 (hal. 7)** — ✅ Didukung. ≥2 kelas sinyal independen (GA + NS + CDN + shortlink + template). Kuat.

**KLASTER_3 (hal. 7)** — ✅ Didukung. ≥3 domain dengan ≥2 kelas sinyal, dedup rapi (eTLD+1). Kuat.

**KLASTER_10 (hal. 7)** — ⚠️ **Perlu verifikasi ketat.** Klaim "11 domain (10 anggota + 1 seed)" dan cap 20/20. Namun:
  - `robotassets.com` adalah **CDN aset**, bukan situs judol mandiri — apakah sah dihitung sebagai "domain anggota klaster"? Secara sinyal independen ia hanya berbagi aset, bukan GA/NS/template yang sama. Ini titik lemah paling jelas.
  - `affordableglasssvc-k7m4x91q.pages.dev` adalah subdomain `pages.dev` — pastikan eTLD+1 diperlakukan konsisten (bukan `pages.dev`).
  - `harta138-alternatif.org` (dengan tanda hubung) vs seed `harta138alternatif.org` (tanpa tanda hubung) — **dua domain berbeda**. Dossier mencampur keduanya; pastikan keduanya memang terdaftar sebagai anggota, bukan typo.
  - Jika `robotassets.com` dikeluarkan, jumlah anggota = 9 → **KLASTER_10 bisa gugur**. Ini risiko terbesar.

**ADS_REDIRECT (hal. 10)** — ✅ Didukung. Rantai redirect terdokumentasi dengan status code dan hop ≤5. Kuat.

**ADS_AUDIT (hal. 10)** — ⚠️ **Klaim lemah.** Tabel klaim menyebut "GA/GTM/Pixel/affiliate/sponsored", tetapi dossier hanya membuktikan **GA (G-0LSM1YJSPZ)** dan shortlink afiliasi. **GTM kosong, Meta Pixel kosong, AdSense kosong** (tertulis "AdSense: | Pixel:" tanpa nilai). Jika rubrik mensyaratkan keempat komponen, klaim ini bisa diturunkan. Minimal: sebutkan eksplisit bahwa GTM/Pixel tidak ditemukan, jangan klaim "lengkap".

**ADS_STORE (hal. 10)** — ✅ Didukung. APK `Harta138-Mod-V1.0.apk` di wave-cdn.com dengan status 200 dan content-type. Kuat (meski bukan Play Store — pastikan rubrik menerima APK direct).

**LEGAL_CLAIM (hal. 10)** — ⚠️ **Klaim lemah / berpotensi overclaim.** Dossier justru menyatakan footer hanya "COPYRIGHT 2026 HARTA138" + tautan `/syarat-dan-ketentuan` yang **404**, tanpa badan hukum, badge 18+, atau nomor lisensi. Artinya klaim "lisensi, ToS, badge 18+, kontak resmi **didokumentasikan**" hanya benar dalam arti "didokumentasikan ketiadaannya". Jika rubrik memberi poin untuk keberadaan klaim legal, ini rawan ditolak. Sebaiknya framing ulang: "tidak ada klaim legal substantif; hanya copyright + ToS 404".

---

## Inkonsistensi yang perlu dibereskan (bisa memicu pertanyaan auditor)
1. **Minimal Deposit:** Ringkasan menyebut "Rp.20.000,-", kutipan verbatim menyebut "Min. Deposit Rp 10.000". **Bertentangan** — perbaiki salah satu.
2. **Jumlah klaster:** Ringkasan "11 domain (10 anggota + 1 seed)" vs `cluster_claim` berisi **10 entri** (termasuk seed). Hitungan tidak konsisten.
3. **Domain seed:** `harta138alternatif.org` (seed) vs `harta138-alternatif.org` (anggota) — pastikan bukan duplikasi/typo.
4. **ASN** diklaim di EVID_ACTIVE tapi tidak eksplisit di teks — tambahkan atau turunkan klaim.
5. **ADS_AUDIT** mengklaim GTM/Pixel padahal kosong — sesuaikan.

## Aturan privasi
✅ **Aman.** Tidak ada NIK/HP mentah. Kontak yang muncul hanya email ketua (`eralsadewa85@gmail.com`) dan LiveChat ID (13247637) — keduanya informasi publik, bukan data pribadi korban. Pernyataan integritas sudah menyebut ini.

## Sinyal klaster tunggal?
Tidak ada klaster yang bergantung pada **satu** sinyal saja — mayoritas anggota berbagi GA + NS + template + CDN (multi-kelas). **Pengecualian:** `robotassets.com` praktis hanya sinyal "CDN aset" — inilah satu-satunya anggota yang mendekati klaster sin
