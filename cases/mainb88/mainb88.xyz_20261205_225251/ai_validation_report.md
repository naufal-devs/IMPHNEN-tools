# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T00:54:43+07:00 WIB

# Pra-Audit Review — SUB-000015 (Tim MEKARA)

## Ringkasan
Secara umum dossier ini **cukup kuat dan konsisten** untuk klaim kategori `judol`. Bukti aktif, keyword, fingerprint, klaster, dan pelacak saling mendukung. Namun ada **beberapa klaim yang lemah/tidak terdukung penuh** dan **satu potensi masalah aturan** yang perlu dicek peserta. Saya tidak memberi skor final — hanya sinyal.

---

## Pemeriksaan per item_code

| item_code | Status | Catatan |
|---|---|---|
| EVID_BASIC | ✅ Terdukung | Screenshot ber-timestamp + HTTP 200 + SHA-256 body ada (Hal. 4). |
| EVID_ACTIVE | ✅ Terdukung | Header, IP, ASN/Cloudflare, registrar, permalink arsip (Hal. 4). |
| EVID_KEYWORD | ✅ Terdukung | Kata kunci judol eksplisit + kutipan verbatim (Hal. 5). |
| EVID_FINGERPRINT | ✅ Terdukung | Favicon mmh3, NS, registrar, CDN (Hal. 4). |
| LINK_ALT | ⚠️ **Lemah** | Lihat poin A. |
| KLASTER_SIG2 | ✅ Terdukung | ≥2 kelas sinyal independen (tracker + mirror) per domain (Hal. 6). |
| KLASTER_3 | ⚠️ **Perlu verifikasi** | Lihat poin B. |
| ADS_AUDIT | ✅ Terdukung | GA/GTM/Pixel terdokumentasi (Hal. 8). |
| ADS_STORE | ⚠️ **Lemah** | Lihat poin C. |
| LEGAL_CLAIM | ✅ Terdukung | Klaim PAGCOR + copyright terdokumentasi (Hal. 8). |

---

## Temuan yang perlu diperhatikan

### A. LINK_ALT — klaim "≥2 mirror" tidak sepenuhnya terbukti di halaman link alternatif
- Dossier menyebut tautan alternatif `https://sundul.in/bola88` dan halaman RTP `https://sundul.in/rtpbola88`, **tetapi tidak ada screenshot/isi halaman `sundul.in`** yang menunjukkan daftar mirror.
- Mirror yang benar-benar terverifikasi (mainbolaasia.cam, sgpbola88.org, bola88bonanza.com) muncul di **bagian klaster (Hal. 6)**, bukan sebagai isi halaman link alternatif.
- **Risiko:** auditor bisa menilai LINK_ALT sebagai "mirror dari klaster", bukan "halaman link alternatif dengan ≥2 mirror". Sebaiknya peserta menambahkan screenshot isi `sundul.in/bola88` yang menampilkan daftar mirror, atau menegaskan bahwa mirror di klaster = mirror yang ditautkan.

### B. KLASTER_3 — dedup & independensi sinyal perlu diperjelas
- Ketiga domain anggota (`mainbolaasia.cam`, `sgpbola88.org`, `bola88bonanza.com`) **semuanya berbagi tracker identik** (GA, GTM, Pixel) dan **canonical yang sama** ke `bola88bonanza.com`.
- Ini memenuhi "≥2 kelas sinyal" secara literal, **tetapi** kelas sinyalnya (`content_tracker_atau_favicon_apk` + `mirror_atau_klaster_terverifikasi`) bisa dianggap **tidak sepenuhnya independen** — tracker dan canonical berasal dari sumber yang sama (halaman yang sama). 
- **Saran:** tegaskan apakah ada sinyal kelas lain (mis. favicon mmh3 identik, TLS SAN, atau IP/ASN) yang memperkuat independensi. Jika hanya tracker+canonical, ini masih bisa diterima tapi rawan dipertanyakan.
- Catatan: `bola88bonanza.com` di klaim `cluster_claim` **tidak muncul sebagai baris "Domain Anggota" dengan nilai bukti konkret sendiri** selain sebagai target canonical — pastikan itu memang dihitung sebagai anggota, bukan hanya target.

### C. ADS_STORE — "APK atau Play Store listing" hanya APK, tanpa bukti Play Store
- Bukti hanya `https://apk.spvbo.com/apk_bola88.apk` (5.05 MB). **Tidak ada listing Play Store** dan **tidak ada bukti APK benar-benar terunduh/terpasang** (hanya URL).
- Klaim "APK teridentifikasi" secara literal terpenuhi, tapi lemah: tidak ada screenshot halaman unduh, tidak ada hash APK, tidak ada bukti ukuran diverifikasi dari respons.
- **Saran:** tambahkan screenshot tombol/halaman unduh APK atau hash file.

### D. Potensi pelanggaran aturan — data pribadi
- ✅ **Aman.** Dossier secara eksplisit menyatakan tidak ada NIK/HP/kredensial. Yang muncul hanya email ketua (`eralsadewa85@gmail.com`) — itu **kontak tim, bukan korban**, jadi tidak melanggar.
- ⚠️ **Perhatian kecil:** bagian pembayaran menyebut "Tidak ada nomor rekening atau nama pemilik yang dicantumkan" — ini justru **penguatan integritas**, bukan pelanggaran. Tidak ada masalah.

### E. Catatan konsistensi lain
- **Waktu temuan** `2026-12-06T00:53:42+07:00` vs header `Date: Sat, 05 Dec 2026 17:49:53 GMT` — konsisten (17:49 UTC = 00:49 WIB, selisih ~4 menit dari timestamp klaim). **Bukan masalah**, tapi jika auditor ketat, pastikan timestamp screenshot = waktu capture yang diklaim.
- **Redirect Hops** hanya berisi 1 hop (200) — tidak ada redirect, jadi klaim "redirect" di judul bagian agak berlebihan, tapi tidak memengaruhi item_code.
- **AdSense** kosong (`AdSense: |`) — tidak diklaim sebagai item, jadi aman, tapi jangan sampai dianggap bukti AdSense.
- **Baseline/tindakan:** "Belum ada tiket abuse" — wajar, bukan pelanggaran.

---

## Kesimpulan pra-audit
- **Klaim kuat & terdukung:** EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, KLASTER_SIG2, ADS_AUDIT, LEGAL_CLAIM.
- **Klaim lemah / perlu penguatan bukti:** **LINK_ALT** (isi halaman mirror tidak ditampilkan), **ADS_STORE** (hanya URL APK, tanpa screenshot/hash).
- **Klaim yang perlu klarifikasi independensi:** **KLASTER_3** (sinyal cenderung dari sumber sama; pastikan dedup & kelas sinyal benar-benar independen).
- **Aturan
