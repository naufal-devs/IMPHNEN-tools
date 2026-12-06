# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T09:21:00+07:00 WIB

# Pra-Audit Review — SUB-000153 (Tim MEKARA)

Berikut pemeriksaan tiap `item_code` terhadap bukti di dossier. Saya **tidak** menetapkan skor; ini hanya catatan kesiapan bukti.

## Ringkasan per item_code

| item_code | Bukti di dossier | Status |
|---|---|---|
| EVID_BASIC | Hal. 5: URL, HTTP 200, SHA-256 body, screenshot ber-timestamp | ✅ Cukup |
| EVID_ACTIVE | Hal. 5: header respons, IP A, NS, registrar, CF-RAY | ✅ Cukup |
| EVID_KEYWORD | Hal. 6: daftar kata kunci + kutipan verbatim (togel, SBOBET, RTP, deposit/WD) | ✅ Cukup |
| EVID_FINGERPRINT | Hal. 5: favicon mmh3, NS, registrar, hosting Cloudflare | ✅ Cukup |
| LINK_ALT | Hal. 7: ≥2 mirror (titi4d.net, titi4d-dotnet4.co/amp/, rtppuncaktiti.vip, dapoerling.com) | ✅ Cukup |
| KLASTER_SIG2 | Hal. 7: sinyal NS + Meta Pixel + LiveChat (≥2 kelas independen) | ⚠️ Lihat catatan A |
| KLASTER_3 | Hal. 7: 5 domain anggota dengan tabel sinyal | ⚠️ Lihat catatan B |
| ADS_AUDIT | Hal. 10: Pixel + LiveChat + Telegram; **GA/GTM/AdSense dinyatakan tidak ditemukan** | ⚠️ Lihat catatan C |
| LEGAL_CLAIM | Hal. 10: klaim "Bandar Togel Terpercaya", copyright, kontak CS | ⚠️ Lihat catatan D |

## Catatan penting

**A. KLASTER_SIG2 — sinyal "independen" perlu diperiksa.** Dossier mengklaim ≥2 kelas sinyal independen, tetapi yang benar-benar terdokumentasi konkret hanya: (1) NS kembar, (2) Meta Pixel 1649852169915283, (3) LiveChat 14119581. Pixel dan LiveChat sama-sama berasal dari **stack marketing yang sama** — auditor bisa berargumen keduanya bukan kelas yang sepenuhnya independen. NS + Pixel sudah memenuhi ≥2 kelas, jadi kemungkinan lolos, tapi sebaiknya tegaskan pemisahan kelasnya secara eksplisit.

**B. KLASTER_3 — ada inkonsistensi NS yang perlu dijelaskan.** Tabel menyebut semua domain berbagi "NS darl/rosa", namun:
- `rtppuncaktiti.vip` tercatat memakai **nadia/ray.ns.cloudflare.com** (bukan darl/rosa).
- `dapoerling.com`, `myforlder.com`, `titi4d-dotnet4.co` memakai **art/oaklyn**.

Jadi klaim "ns_kembar_darl_rosa" yang diulang di setiap baris **tidak akurat** untuk 4 dari 5 domain. Yang benar: ada dua pasang NS berbeda (darl/rosa untuk seed+titi4d.net; art/oaklyn untuk tiga domain lain). Ini masih bisa jadi klaster yang sah via sinyal lain (tautan eksplisit, Pixel, LiveChat), tetapi **teks sinyal harus dikoreksi** agar tidak dianggap klaim lemah/berlebihan. Ini titik paling rawan.

**C. ADS_AUDIT — klaim "audit pelacak lengkap" vs kenyataan.** Dossier sendiri menyatakan **GA, GTM, dan AdSense tidak ditemukan**. Yang ada hanya Meta Pixel, LiveChat, dan Telegram CS. Item ini menuntut "GA/GTM/Pixel/affiliate/sponsored". Jika rubrik mensyaratkan keberadaan GA/GTM, klaim ini berisiko ditolak — namun jika cukup "audit lengkap yang mendokumentasikan ada/tidaknya", maka dokumentasi eksplisit "tidak ditemukan" justru valid. **Klarifikasi ke rubric** disarankan; jangan mengklaim "lengkap" tanpa menegaskan bahwa ketiadaan GA/GTM juga merupakan hasil audit.

**D. LEGAL_CLAIM — bukti tipis.** Yang terdokumentasi hanya frasa "Bandar Togel Terpercaya" dan copyright. **Tidak ada** badge 18+, tidak ada halaman ToS/Privacy yang dikutip, tidak ada klaim lisensi resmi. Item menyebut "lisensi, ToS, badge 18+, kontak resmi" — dossier hanya kuat pada kontak CS (Telegram/WhatsApp). Pertimbangkan menurunkan ekspektasi atau menambah kutipan ToS/footer jika ada.

**E. Integritas data pribadi — AMAN.** Tidak ada NIK/HP mentah. Kontak yang muncul hanya email ketua (`eralsadewa85@gmail.com`) dan nomor CS yang "disamarkan" via WhatsApp — keduanya bukan data korban. ✅ Tidak ada pelanggaran.

**F. Catatan kecil lain:**
- `cluster_claim` berisi 5 domain, tetapi narasi ringkasan menyebut "klaster 6 domain eTLD+1" — **hitung ulang**: seed + 5 = 6, konsisten, tapi pastikan tidak ada domain ke-7 yang terlewat/berlebih.
- `titi4d-dotnet4.co` adalah domain `.co` — pastikan eTLD+1 benar (bukan subdomain).
- Bagian `[SEC:ACTION]` menyatakan "Belum ada tindakan/tiket abuse" — jika ada item ACT_* di rubrik, ini bisa memengaruhi milestone; pastikan memang tidak diklaim.

## Rekomendasi tindakan (untuk peserta)
1. **Perbaiki teks sinyal NS** di tabel klaster (poin B) — ini yang paling mungkin memicu sanggahan auditor.
2. **Tegaskan independensi kelas sinyal** untuk KLASTER_SIG2 (poin A).
3. **Klarifikasi cakupan ADS_AUDIT** (poin C) — nyatakan eksplisit bahwa ketiadaan GA/GTM adalah temuan audit, bukan kelalaian.
4. **Perkuat atau sesuaikan LEGAL_CLAIM** (poin D) — tambahkan kutipan ToS/footer bila ada.

Tidak ada pelanggaran aturan data pribadi. Keputusan akhir tetap di tangan peserta.
