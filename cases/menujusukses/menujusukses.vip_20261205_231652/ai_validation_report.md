# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T07:10:29+07:00 WIB

# Review Pra-Audit — SUB-000049 (Tim MEKARA)

## Ringkasan
Secara umum dossier **cukup kuat dan konsisten**: 11 item_code yang diklaim semuanya punya jejak bukti di teks, dan klaster 7 domain (eTLD+1) terverifikasi dengan sinyal silang. Ada beberapa catatan yang perlu diperhatikan sebelum audit final.

---

## 1. Verifikasi item_code → bukti

| item_code | Hal. | Bukti di dossier | Status |
|---|---|---|---|
| EVID_BASIC | 3 | HTTP 200, SHA-256 body, screenshot bertimestamp, registrar Dynadot | ✅ Kuat |
| EVID_ACTIVE | 3 | Header respons lengkap (CF-RAY, Server, Set-Cookie), IP/ASN, NS | ✅ Kuat |
| EVID_KEYWORD | 4 | Kata kunci (gacor, slot, togel, parlay, casino, RTP), kutipan verbatim, progressive jackpot | ✅ Kuat |
| EVID_FINGERPRINT | 3 | Registrar, NS Cloudflare, favicon mmh3, CDN | ✅ Kuat |
| LINK_ALT | 5 | ≥2 mirror eksplisit (canonical, amphtml, 302) | ✅ Kuat |
| KLASTER_SIG2 | 5 | ≥2 kelas sinyal (DNS/NS, registrar, shared asset, redirect) | ✅ Kuat |
| KLASTER_3 | 5 | 7 domain eTLD+1 dengan ≥2 kelas sinyal, dedup rapi | ✅ Kuat |
| ADS_REDIRECT | 8 | 3 rantai 302 terdokumentasi, semua 2 hop (≤5) | ✅ Kuat |
| ADS_STORE | 8 | APK linkapk.org/2025/Slot69.apk + portal download | ✅ Kuat |
| LEGAL_CLAIM | 8 | Badge PAGCOR, MGA, GLI, BMM, iTech Labs, Infini88 | ✅ Kuat |
| LEGAL_INCONSISTENT | 8 | Klaim badge tanpa badan hukum/nomor izin | ⚠️ Lihat catatan |

---

## 2. Catatan & Peringatan

### ⚠️ (a) LEGAL_INCONSISTENT — klaim lemah secara eksplisit
Dossier menyatakan badge PAGCOR/MGA/GLI/BMM/iTech Labs diklaim **"tanpa badan hukum maupun nomor izin resmi"**. Ini adalah **argumen ketiadaan (absence of evidence)**, bukan bukti positif inkonsistensi. Untuk memperkuat:
- Tunjukkan **kontradiksi konkret** — mis. badge PAGCOR tapi tidak ada di daftar lisensi resmi PAGCOR, atau entitas/alamat fiktif yang bisa dicek.
- Tanpa itu, auditor bisa menurunkan item ini dari SEMI 3 menjadi klaim lemah.

### ⚠️ (b) Sinyal klaster — beberapa kelas berpotensi tidak independen
Klaster kuat, tetapi perhatikan **overlap kelas sinyal**:
- `ns_cloudflare_kembar_alice_justin` hanya mengikat **lanjutmain69.click ↔ ligasumut.com** (2 domain). Domain lain (slot69login1, slot69group.ink, polaspadegaming) memakai NS **berbeda** (naya/rory, keyla/maciej). Jadi sinyal NS **bukan** sinyal global klaster — pastikan tidak dihitung sebagai kelas independen untuk domain yang tidak memakainya.
- `registrar_kembar_spaceship` hanya mengikat **slot69login1, slot69group.ink, polaspadegaming** — bukan seluruh 7.
- `shared_asset_host` (img/source.ligasumut.com) adalah sinyal paling kuat & menyeluruh — bagus.
- **Risiko**: jika auditor menghitung "≥2 kelas independen" per domain, cek ulang tiap domain benar-benar punya 2 kelas **berbeda**, bukan dua varian sinyal yang sama (mis. canonical + amphtml keduanya "link rel" — bisa dianggap satu kelas).

### ⚠️ (c) KLASTER_3 — jumlah domain
`cluster_claim` berisi **7 domain**, tetapi seed (`menujusukses.vip`) tidak termasuk dalam array `cluster_claim`. Pastikan aturan KLASTER_3 menghitung seed + anggota atau hanya anggota — jika hanya anggota, 7 ≥ 3 aman; jika seed harus masuk, konsistenkan.

### ⚠️ (d) Bagian PAY kosong
`[SEC:PAY]` menyatakan "Belum ada data instrumen pembayaran". Tidak ada item_code PAY yang diklaim, jadi **tidak masalah untuk skor klaim**, tetapi melemahkan narasi "portal judi" — pertimbangkan menambah bukti deposit/WD (rekening/e-wallet) bila tersedia, karena EVID_KEYWORD menyebut "deposit/WD" namun tidak ada bukti konkret halaman deposit.

### ⚠️ (e) Data pribadi korban
Pernyataan integritas menyebut tidak ada NIK/HP mentah — **terverifikasi**: tidak ada NIK/HP di dossier. ✅ Aman. (Email ketua `eralsadewa85@gmail.com` adalah kontak tim, bukan korban — OK.)

### ℹ️ (f) Konsistensi kecil
- `[SEC:ACTIVE]` menulis `Content-Language: en` padahal konten berbahasa Indonesia — bukan masalah, hanya catatan.
- crt.sh di bagian klaster **kosong** (tidak ada entri ditampilkan) meski disebut di metode. Jika ingin memakai TLS SAN sebagai sinyal, lampirkan entri crt.sh yang sebenarnya.
- `found_at` 2026-12-05 konsisten di seluruh dokumen. ✅

---

## 3. Kesimpulan Pra-Audit
- **11/11 item_code memiliki bukti pendukung** di teks dossier. ✅
- **Klaster 7 domain** terverifikasi dengan bukti konkret; sinyal terkuat = shared asset host + redirect 302 + canonical/amphtml.
- **Titik lemah utama**: `LEGAL_INCONSISTENT` (argumen ketiadaan) dan **potensi double-counting kelas sinyal** pada NS/registrar yang hanya mengikat subset domain.
- **Tidak ada pelanggaran data pribadi** (NIK/HP) terdeteksi.

**Saran prioritas:** (1) perkuat LEGAL_INCONSISTENT dengan kontradiksi konkret; (2) sajikan matriks sinyal per-domain agar jelas tiap domain punya ≥2 kelas **independen**; (3) lengkapi bukti pembayaran bila ada.

*Catatan: ini review pra-audit, bukan skor final. Keputusan akhir di tangan peserta/auditor.*
