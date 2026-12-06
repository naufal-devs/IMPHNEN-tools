# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T10:40:41+07:00 WIB

# Pra-Audit Review — SUB-000173 (MEKARA)

## Ringkasan
Secara umum dossier ini **cukup kuat dan konsisten**: klaim klaster didukung rantai redirect 302 yang eksplisit, ada bukti pelacak (Meta Pixel + GA4 + LiveChat ID), dan tidak ada data pribadi korban mentah. Namun ada **beberapa klaim yang lemah atau berisiko** yang perlu Anda pertimbangkan sebelum submit. Saya tidak memberi skor final — hanya menandai titik rawan.

---

## Pemeriksaan per item_code

| item_code | Status bukti | Catatan |
|---|---|---|
| **EVID_BASIC** | ✅ Kuat | HTTP 200, screenshot ber-timestamp, SHA-256 body, header lengkap. |
| **EVID_ACTIVE** | ✅ Kuat | Header, IP, ASN (Cloudflare), registrar NameCheap, permalink arsip. |
| **EVID_KEYWORD** | ✅ Kuat | Kata kunci judol eksplisit (togel, slot, RTP, deposit/WD, bank/e-wallet). |
| **EVID_FINGERPRINT** | ⚠️ **Lemah** | Yang benar-benar ada: registrar, NS, favicon mmh3, hosting Cloudflare. **Framework/tema/vendor tidak disebut eksplisit** di dossier. Klaim "Framework, tema/vendor, hosting, registrar, CDN" — hanya hosting/registrar/CDN yang terbukti. Pertimbangkan menambah bukti framework (mis. generator meta, path aset) atau turunkan ekspektasi. |
| **LINK_ALT** | ✅ Kuat | ≥2 mirror eksplisit (koneksi.app, opung.link, nenek.link, rtpparis123kelapa, paris123strike). |
| **KLASTER_SIG2** | ✅ Kuat | ≥2 kelas sinyal independen (redirect 302 + pelacak + tautan eksplisit). |
| **KLASTER_3** | ✅ Kuat | ≥3 domain dengan ≥2 kelas sinyal, dedup eTLD+1 rapi. |
| **ADS_REDIRECT** | ✅ Kuat | Rantai 302 terdokumentasi, ≤5 hop (1 hop per rantai). |
| **ADS_AUDIT** | ⚠️ **Sebagian** | GA4 + Meta Pixel + LiveChat + Telegram terdokumentasi. **GTM dan AdSense dinyatakan tidak ditemukan** — itu jujur dan baik, tapi pastikan aturan item mengizinkan "audit lengkap" walau GTM/AdSense absen. Jika item mensyaratkan keempatnya hadir, ini titik rawan. |
| **LEGAL_CLAIM** | ✅ Kuat (sebagai klaim negatif) | Footer menu + copyright terdokumentasi; **tidak ada badan hukum/PSE** — ini justru bukti bagus untuk judol. |

---

## Sinyal klaster tunggal / risiko
- **Klaster bergantung pada satu jalur redirect** (opung.link → rtpparis123kelapa → nenek.link → paris123strike). Ini **satu rantai**, bukan beberapa jalur independen. Untuk KLASTER_3 secara teknis lolos (≥3 domain, ≥2 kelas sinyal), tapi ketahanan klaster bergantung pada satu ekosistem shortlink. **Bukan pelanggaran**, hanya catatan ketahanan.
- **Meta Pixel ID sama** (1106891328632694 & 3171583343030648) muncul di seed dan disebut di semua anggota — ini sinyal kuat, tapi pastikan di halaman bukti benar-benar terlihat tertanam di domain anggota, bukan hanya di seed.

---

## Potensi pelanggaran aturan
- ✅ **Tidak ada NIK/HP korban mentah** — dossier hanya memuat email ketua (`eralsadewa85@gmail.com`), yang memang info publik tim, bukan data korban. Aman.
- ✅ **Tidak ada kredensial bocor** — hanya PHPSESSID di header (bukan data pribadi).
- ⚠️ **Kontak ketua = email pribadi** — pastikan ini memang kontak resmi yang didaftarkan, bukan kebocoran.
- ⚠️ **`ai_used` menyebut model "uncensored"** — pastikan aturan hackathon mengizinkan model apa pun; jika ada batasan model, cek.

---

## Rekomendasi tindakan (opsional, keputusan Anda)
1. **EVID_FINGERPRINT**: tambahkan bukti framework/tema (meta generator, path `/wp-content/`, dsb.) atau sesuaikan narasi klaim agar tidak overclaim.
2. **ADS_AUDIT**: pastikan definisi "audit lengkap" di aturan item tidak mewajibkan GTM/AdSense hadir; jika ya, pertimbangkan menurunkan atau menambah bukti.
3. **Klaster**: pertimbangkan menambah 1 jalur redirect independen (jika ada) untuk memperkuat ketahanan, meski tidak wajib.
4. **Verifikasi manual**: dossier menyatakan "seluruh klaim diverifikasi manual" — pastikan memang ada catatan verifikasi manual (bukan hanya AI) untuk tiap item, terutama EVID_FINGERPRINT dan ADS_AUDIT.

---

**Kesimpulan pra-audit:** 8/10 item didukung kuat; 2 item (EVID_FINGERPRINT, ADS_AUDIT) perlu perhatian. Tidak ada pelanggaran aturan data pribadi. Keputusan akhir tetap di tangan Anda.
