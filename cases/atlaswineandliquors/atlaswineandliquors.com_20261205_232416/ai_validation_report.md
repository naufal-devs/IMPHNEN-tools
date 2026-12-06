# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T07:45:04+07:00 WIB

# Review Pra-Audit — SUB-000151 (Tim MEKARA)

## 1. Verifikasi item_code → bukti dossier

| item_code | Bukti di dossier | Status |
|---|---|---|
| EVID_BASIC | Hal. 4: HTTP 200, SHA-256 body, screenshot ber-timestamp | ✅ Kuat |
| EVID_ACTIVE | Hal. 4: header respons, IP A, NS Cloudflare, registrar GoDaddy | ✅ Kuat |
| EVID_KEYWORD | Hal. 5: daftar kata kunci + kutipan verbatim RTP/deposit/WD/bonus | ✅ Kuat |
| EVID_FINGERPRINT | Hal. 4: favicon mmh3, NS, registrar, CDN Cloudflare | ✅ Cukup (lihat catatan) |
| LINK_ALT | Hal. 6: ≥2 mirror (okay.tokyo, tokyo88d.com, tokyoo88.com, dll.) | ✅ Kuat |
| KLASTER_SIG2 | Hal. 6: sinyal dari kelas berbeda (redirect, registrar, aset, AMP) | ✅ Kuat |
| KLASTER_3 | Hal. 6: 5 domain non-seed, dedup eTLD+1 rapi | ✅ Kuat |
| ADS_REDIRECT | Hal. 8: rantai 3-hop terdokumentasi (≤5 hop) | ✅ Kuat |
| ADS_AUDIT | Hal. 8: GA G-M7BZ346GN7, GTM-5KRKGGMR, GTM-N7BDPG6, ref afiliasi | ✅ Kuat |
| ADS_STORE | Hal. 8: APK CloudFront 20.735.848 byte, HTTP 200 | ✅ Kuat |
| LEGAL_CLAIM | Hal. 8: GLI, NEXUS, 18+, copyright | ⚠️ **Lemah** |
| LEGAL_INCONSISTENT | Hal. 8: "tanpa badan hukum/nomor izin; cloaking Xiaomi" | ⚠️ **Lemah** |

## 2. Klaim lemah yang perlu diperkuat

**LEGAL_CLAIM (Hal. 8)** — Hanya berupa daftar label ("GLI; NEXUS; 18+; Copyright"). Tidak ada kutipan verbatim, tidak ada lokasi elemen (footer/modal), tidak ada screenshot spesifik. Untuk kelas AUTO 2, sebaiknya lampirkan kutipan teks persis + URL halaman tempat klaim legal muncul.

**LEGAL_INCONSISTENT (Hal. 8)** — Ini kelas **SEMI (3 poin)** dan paling rawan gugur. Bukti saat ini hanya frasa "tanpa badan hukum/nomor izin; cloaking Xiaomi". Belum ada:
- Kutipan klaim lisensi yang diklaim vs. fakta (mis. "licensed by X" tapi X tidak ada di registri).
- Bukti entitas/alamat fiktif (jika diklaim).
- Penjelasan eksplisit mengapa cloaking Xiaomi = inkonsistensi (template toko Xiaomi vs. konten judol).

**Rekomendasi:** tambahkan tabel dua kolom "Klaim di situs" vs "Fakta terverifikasi" agar inkonsistensi terbukti, bukan sekadar disimpulkan.

## 3. Sinyal klaster — cek independensi

Klaster 5 domain kuat, **tetapi ada risiko "klaster tunggal"** pada kolom sinyal: keempat domain tokyo88 (okay.tokyo, tokyo88d.com, login.tokyo88link.net, tokyoo88.com) memakai **deskripsi sinyal yang identik** (amphtml_pub, rantai_redirect, registrar_namecheap, host_aset). Ini bisa dibaca auditor sebagai **satu kelas sinyal yang direplikasi**, bukan 4 sinyal independen.

Yang benar-benar **independen** dan membedakan:
- **meubelkayumurah.pics** → registrar **Dynadot** (beda dari NameCheap), NS donna/pablo → sinyal hosting aset yang berbeda. ✅
- **Seed** → registrar **GoDaddy**, NS hattie/john → beda registrar. ✅
- **Rantai redirect 3-hop** dengan ref `ty8depo5k` → sinyal fungsional (bukan infrastruktur). ✅

**Saran:** di narasi klaster, tegaskan bahwa minimal 2 kelas sinyal **benar-benar berbeda** (mis. registrar GoDaddy vs NameCheap vs Dynadot + rantai redirect + aset AMP), agar KLASTER_SIG2/KLASTER_3 tidak dianggap single-cluster.

## 4. Potensi pelanggaran aturan

- **NIK/HP korban mentah:** ✅ Tidak ditemukan. Kontak `eralsadewa85@gmail.com` adalah kontak ketua tim, bukan korban — aman.
- **Modifikasi DOM:** Dinyatakan "tanpa edit DOM" — konsisten dengan metode pasif. ✅
- **Data pribadi lain:** Tidak ada kredensial/email pengguna yang bocor di kutipan. ✅
- **Konsistensi waktu:** `found_at` 2026-12-05T23:24:16+07:00 = 16:24:22 GMT pada header — **konsisten**. ✅
- **Milestone ACT_*:** Dossier menyebut "Total Klaim 25, Cap klaster 20/20" tetapi **tidak ada item ACT_*** eksplisit di claims.json. Pastikan aturan milestone ACT_* memang terpenuhi; jika tidak, angka 25 berpotensi tidak cocok dengan 12 item yang diklaim (12 item ≠ 25 poin). **Cek ulang aritmetika poin.**

## 5. Catatan kecil

- **EVID_FINGERPRINT**: favicon mmh3 + NS + registrar sudah cukup, tapi tidak ada bukti framework/tema/vendor eksplisit (hanya "template cloaking Xiaomi" di narasi). Tambahkan jika ingin lebih kuat.
- **ADS_AUDIT**: AdSense dan Meta Pixel **kosong** — sudah jujur ditulis kosong, tapi pastikan tidak diklaim "lengkap" di narasi.
- **Redirect Hops Home** hanya berisi 1 entri (200) — berbeda dari rantai 3-hop di bawahnya; pastikan tidak membingungkan auditor (dua konteks: home vs. kampanye).

## Ringkasan

- **Kuat:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, LINK_ALT, KLASTER_3, ADS_REDIRECT, ADS_STORE.
- **Perlu diperkuat:** LEGAL_CLAIM, LEGAL_INCONSISTENT (kutipan verbatim + tabel klaim vs fakta).
- **Risiko interpretasi:** sinyal klaster tokyo88 terlihat homogen — tegaskan independensi kelas sinyal.
- **Tidak ada pelang
