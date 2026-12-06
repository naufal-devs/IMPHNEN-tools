# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T08:37:43+07:00 WIB

# Review Pra-Audit — SUB-000052 (Tim MEKARA)

## Ringkasan Verdict per Item

| item_code | Bukti di Dossier | Status |
|---|---|---|
| EVID_BASIC | Hal. 4: HTTP 200, SHA-256, screenshot timestamp, DNS/NS/registrar | ✅ Kuat |
| EVID_ACTIVE | Hal. 4: header respons, IP, ASN (implisit via Cloudflare), permalink | ⚠️ Lihat catatan |
| EVID_KEYWORD | Hal. 5: kata kunci + kutipan verbatim RTP/deposit/WD/bonus | ✅ Kuat |
| EVID_FINGERPRINT | Hal. 4: registrar, NS, favicon mmh3, TLS SAN | ✅ Kuat |
| LINK_ALT | Hal. 6: ≥2 mirror (rajazeus-alt, link1/link2, dll.) | ✅ Kuat |
| KLASTER_SIG2 | Hal. 6: ≥2 kelas sinyal (rel=amphtml, registrar, shortlink, host aset) | ✅ Kuat |
| KLASTER_3 | Hal. 6: 8 domain non-seed, dedup eTLD+1 rapi | ✅ Kuat |
| ADS_REDIRECT | Hal. 9: rantai 3-hop & 2-hop terdokumentasi (≤5 hop) | ✅ Kuat |
| ADS_AUDIT | Hal. 9: **GA/GTM/Pixel kosong**, hanya affiliate/postback | ⚠️ **Lemah** |
| ADS_STORE | Hal. 9: APK CloudFront 20.5 MB HTTP 200 | ✅ Kuat |
| LEGAL_CLAIM | Hal. 9: 18+, ToS, responsible gambling | ✅ Cukup |
| LEGAL_INCONSISTENT | Hal. 9: badge GLI/Nexus tanpa badan hukum resmi | ⚠️ **Lemah** |

---

## Temuan Kritis

### 1. ⚠️ ADS_AUDIT — klaim "Audit pelacak lengkap" tidak didukung
Dossier hanya menulis:
- `GA: | GTM:` → **kosong**
- `AdSense: | Pixel:` → **kosong**
- Yang ada hanya **affiliate/postback** (`aksescepat.autos/rtp`, `/telegram`, `/officialwa`, `?register&ref`).

Item ini mensyaratkan **GA/GTM/Pixel/affiliate/sponsored**. Empat dari lima komponen tidak terisi. Klaim "lengkap" berisiko diturunkan auditor. **Saran:** ubah dasar klaim menjadi "affiliate/postback terverifikasi" atau lengkapi bukti GTM/Pixel jika memang ada di HTML mentah.

### 2. ⚠️ LEGAL_INCONSISTENT — bukti inkonsistensi tipis
Dasar klaim hanya: *"badge GLI/Nexus tanpa badan hukum resmi."* Ini **satu sinyal**, bukan pembuktian inkonsistensi berlapis (mis. lisensi palsu + entitas fiktif + alamat palsu). Kelas SEMI (3 poin) menuntut bukti lebih tegas. **Saran:** tambahkan bukti konkret — mis. nomor lisensi GLI yang tidak terdaftar di registry GLI, atau alamat kantor yang tidak valid — agar tidak dianggap klaim lemah.

### 3. ⚠️ EVID_ACTIVE — ASN tidak eksplisit
Dasar klaim menyebut "header, IP, ASN, permalink arsip". Di Hal. 4 **ASN tidak ditulis** (hanya IP Cloudflare 104.21.91.46 / 172.67.166.185). Permalink arsip juga tidak terlihat eksplisit (hanya screenshot ber-timestamp). **Saran:** cantumkan ASN (Cloudflare AS13335) dan URL arsip (mis. Wayback/arsip lokal) agar klaim sesuai dasar.

### 4. ⚠️ Sinyal klaster — potensi "klaster tunggal"
Klaster 8 domain **kuat secara jumlah**, tetapi sebagian besar sinyal bertumpu pada **satu pola**: `rel=amphtml` + registrar NameCheap + Cloudflare NS. Kelas sinyal independen yang benar-benar berbeda:
- (a) rel=amphtml / tautan hardcoded
- (b) registrar konsisten (NameCheap)
- (c) shortlink/redirect (aksescepat → zeuspro/telegram)
- (d) host aset (storage.rajazeus.uk.com)

Ini **≥2 kelas independen** → KLASTER_SIG2 aman. Namun **catatan**: NS Cloudflare berbeda-beda per domain (coby/sasha, rajeev/venus, heather/rex, houston/irena, maleah/sevki) — jangan dihitung sebagai sinyal "NS konsisten", karena justru **tidak konsisten**. Pastikan auditor tidak salah membaca ini sebagai kelemahan klaster.

### 5. ✅ Tidak ada pelanggaran data pribadi
Pernyataan integritas menyebut tidak ada NIK/HP mentah. Di excerpt **tidak ditemukan** NIK/HP korban. Kontak ketua (`eralsadewa85@gmail.com`) adalah kontak tim, bukan korban — aman. **Tidak ada pelanggaran.**

### 6. ℹ️ Catatan kecil
- `tools_used` memuat `"none"` — sebaiknya dihapus/divalidasi agar tidak dianggap tool tak terpakai.
- `[SEC:PAY]` kosong ("Belum ada data instrumen pembayaran") — **tidak ada klaim PAY** di claims.json, jadi konsisten. Namun jika kategori judol menuntut bukti deposit, ini titik lemah naratif (bukan item_code).
- `found_at` 2026-12-05 vs header `Date: Sat, 05 Dec 2026` → **konsisten**. ✅

---

## Rekomendasi Tindakan (untuk peserta)
1. **Perbaiki ADS_AUDIT**: isi GTM/Pixel atau turunkan klaim ke affiliate-only.
2. **Perkuat LEGAL_INCONSISTENT**: tambah ≥1 bukti konkret (registry GLI, alamat fiktif).
3. **Lengkapi EVID_ACTIVE**: tulis ASN + permalink arsip eksplisit.
4. **Hapus `"none"`** dari tools_used.
5. **Pertahankan** klaster — sudah kuat, tapi pastikan narasi tidak mengklaim "NS konsisten".

**Tidak ada pelanggaran aturan data pribadi.** Skor final tetap di tangan peserta; review ini hanya penanda risiko pra-audit.
