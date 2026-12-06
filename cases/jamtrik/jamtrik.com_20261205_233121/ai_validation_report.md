# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T07:52:00+07:00 WIB

# Review Pra-Audit — SUB-000166 (MEKARA)

## Ringkasan
Secara umum dossier ini **kuat dan konsisten**: klaim klaster didukung sinyal silang yang saling mengunci (GA4 identik, 13 Meta Pixel identik, LiveChat 11763000, NS kembar darl/rosa, rel=canonical/amphtml). Namun ada beberapa **titik lemah** yang perlu diperbaiki sebelum audit final.

---

## Pemeriksaan Per item_code

| item_code | Hal. | Status | Catatan |
|---|---|---|---|
| EVID_BASIC | 5 | ✅ | HTTP 200, screenshot ber-timestamp, SHA-256, registrar. Memadai. |
| EVID_ACTIVE | 5 | ✅ | Header mentah, IP, ASN/CF-RAY, permalink. Memadai. |
| EVID_KEYWORD | 6 | ✅ | Kata kunci + kutipan verbatim + RTP/deposit/bonus. Memadai. |
| EVID_FINGERPRINT | 5 | ✅ | Favicon mmh3, NS, registrar, CDN. Memadai. |
| LINK_ALT | 7 | ⚠️ | Ada ≥2 mirror, **tapi** mirror di sini adalah anggota klaster yang sama (jamtoto, ampjamtoto2, jamistimewa). Perlu ditegaskan bahwa ini benar-benar "link alternatif" yang ditautkan dari seed, bukan sekadar klaim klaster. |
| KLASTER_SIG2 | 7 | ✅ | ≥2 kelas sinyal independen (tracker + NS + rel-tag + LiveChat). Memadai. |
| KLASTER_3 | 7 | ⚠️ | Lihat catatan klaster di bawah. |
| ADS_AUDIT | 10 | ⚠️ | GA4 + 13 Pixel + LiveChat + widget terdaftar, **tapi** field "AdSense" kosong dan "affiliate/postback" hanya diisi ulang dengan daftar tracker yang sama. Perlu dibedakan: mana bukti afiliasi/postback sesungguhnya? |
| LEGAL_CLAIM | 10 | ⚠️ | Hanya "copyright JAMTOTO tanpa badan hukum maupun nomor lisensi". Badge 18+ dan kontak resmi **tidak didokumentasikan eksplisit**. |

---

## Peringatan Kritis

### 1. Klaster — potensi "klaster tunggal" (single-signal family)
Klaim klaster 5 domain bertumpu pada **satu keluarga sinyal pelacak yang sama** (GA4 G-51YK1DR742 + 13 Pixel + LiveChat 11763000). Ini memang lintas-domain, tetapi semuanya berasal dari **satu operator** — jadi bukan benar-benar "independen antar-operator". Yang menyelamatkan: ada sinyal **struktural non-tracker** (NS kembar darl/rosa, rel=canonical, rel=amphtml, host widget/banner). **Saran:** pastikan tiap anggota klaster punya minimal satu sinyal struktural yang berdiri sendiri, jangan hanya mengandalkan tracker identik. Saat ini `jam-indo.it.com` hanya dibuktikan lewat host banner — **paling lemah** di antara lima; pertimbangkan bukti tambahan (NS/registrar/rel-tag).

### 2. NS "kembar" tidak seragam
- `jamtrik.com`, `jamistimewa.com`, `fkupon.com` → NS darl/rosa ✅
- `jamtoto.com` → NS **kim/todd** ❌
- `ampjamtoto2.com` → NS **edna/zac** ❌

Dossier menyebut "NS darl/rosa match" secara general, padahal 2 dari 5 anggota **tidak** memakai pasangan itu. Perjelas agar tidak terbaca overclaim.

### 3. ADS_AUDIT — AdSense kosong
Field "AdSense:" kosong. Jika memang tidak ada AdSense, tulis eksplisit "tidak ditemukan" — jangan biarkan kosong. Bagian "Pelacak Afiliasi / Postback" juga hanya mengulang daftar GA4/Pixel/LiveChat; **belum ada bukti parameter afiliasi/postback** (mis. `?ref=`, `aff=`, endpoint postback). Ini bisa dipersoalkan auditor.

### 4. LEGAL_CLAIM — badge 18+ & kontak resmi
Klaim menyebut "badge 18+, kontak resmi didokumentasikan", tetapi teks hanya menampilkan pernyataan copyright tanpa lisensi. **Tidak ada kutipan badge 18+ maupun kontak resmi** (email/WA/Telegram). Tambahkan kutipan verbatim atau screenshot.

### 5. Data pribadi (NIK/HP)
Pernyataan integritas menyebut "tidak ada NIK/HP korban". Secara isi dossier **konsisten** — tidak ada NIK/HP mentah yang bocor. ✅ Tidak ada pelanggaran. (Catatan: kontak ketua `eralsadewa85@gmail.com` adalah kontak tim, bukan korban — aman.)

### 6. Konsistensi kecil
- Ringkasan menyebut "6 domain eTLD+1 unik" (seed + 5), sedangkan `cluster_claim` berisi 5 anggota non-seed — konsisten, tapi pastikan tabel klaster tidak terhitung dobel.
- `crt.sh:` dan `TLS SAN:` di bagian klaster **kosong isinya** (hanya label). Isi atau hapus.

---

## Rekomendasi Tindakan (untuk peserta)
1. Perkuat bukti `jam-indo.it.com` (sinyal struktural tambahan).
2. Koreksi narasi NS: sebutkan 2 domain beda NS, jangan generalisasi "match".
3. Isi eksplisit status AdSense ("tidak ditemukan") dan tambahkan bukti parameter afiliasi/postback nyata.
4. Tambahkan kutipan/screenshot badge 18+ dan kontak resmi untuk LEGAL_CLAIM.
5. Isi bagian TLS SAN / crt.sh yang masih kosong.
6. Tegaskan LINK_ALT sebagai mirror yang ditautkan dari seed (bukan sekadar anggota klaster).

**Status: LAYAK diajukan, dengan 6 perbaikan di atas.** Keputusan akhir tetap di tangan peserta.
