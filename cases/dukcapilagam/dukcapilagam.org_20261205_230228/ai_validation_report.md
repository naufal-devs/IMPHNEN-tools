# Tinjauan Pra-Audit oleh deepseek/deepseek-v4.1-flash:uncensored
Waktu: 2026-12-06T01:16:11+07:00 WIB

# Pra-Audit Review — SUB-000033 (Tim MEKARA)

Berikut pemeriksaan per item_code terhadap bukti di dossier. Saya tidak memberi skor final; ini catatan kesiapan bukti.

## Ringkasan cepat
- **9 item_code diklaim**, semuanya punya rujukan halaman.
- **Bukti kuat**: EVID_BASIC, EVID_ACTIVE, EVID_KEYWORD, EVID_FINGERPRINT, KLASTER_3, KLASTER_10.
- **Perlu perhatian**: LINK_ALT, KLASTER_SIG2, LEGAL_CLAIM.
- **Tidak ada pelanggaran data pribadi** terdeteksi (tidak ada NIK/HP mentah; hanya email ketua tim yang memang kontak resmi).

---

## Pemeriksaan per item

**EVID_BASIC (Hal. 4)** — ✅ Didukung. Ada URL final, status HTTP 200, SHA-256 body, screenshot ber-timestamp, ringkasan. Cukup.

**EVID_ACTIVE (Hal. 4)** — ✅ Didukung. Header respons, IP (Cloudflare), NS, registrar/abuse, favicon mmh3. Namun **catatan**: klaim menyebut "ASN" dan "permalink arsip" — di dossier **tidak terlihat nilai ASN eksplisit** maupun **URL arsip (mis. Wayback)**. Hanya ada `CF-RAY` dan timestamp. Sebaiknya tambahkan ASN dan tautan arsip, atau sesuaikan dasar klaim agar tidak overclaim.

**EVID_KEYWORD (Hal. 5)** — ✅ Didukung kuat. Judul, daftar kata kunci, kutipan verbatim (deposit, bonus, RTP-adjacent, pasaran bola). Memenuhi elemen judol.

**EVID_FINGERPRINT (Hal. 4)** — ⚠️ Sebagian. Yang tampak: hosting (Cloudflare), registrar (NameCheap), favicon mmh3, TLS SAN. **Framework/tema/vendor dan CDN** disebut di dasar klaim tetapi **tidak eksplisit** di halaman 4 (Cloudflare bisa dianggap CDN, tapi framework/vendor tidak terlihat). Perkuat atau turunkan cakupan klaim.

**LINK_ALT (Hal. 6)** — ⚠️ Lemah. Dasar klaim: "halaman link alternatif dengan ≥2 mirror". Di dossier, mirror muncul sebagai **daftar URL di bagian klaster**, bukan sebagai **halaman link alternatif** yang menampilkan mirror. Tidak ada bukti bahwa salah satu domain punya halaman "Link Alternatif" berisi ≥2 mirror. **Risiko**: dianggap mirror-list internal, bukan halaman link alternatif. Perlu screenshot halaman link alternatif, atau klarifikasi definisi.

**KLASTER_SIG2 (Hal. 6)** — ⚠️ Perlu diperiksa. Klaim: "≥2 sinyal dari ≥2 kelas independen". Tabel klaster **mengulang kelas sinyal yang sama** untuk semua domain: `pola_penamaan_seri_spoof_dukcapil` + `canonical_astoreisgood_origin_ip_dan_livechat`. Kelas kedua tampak **digabung** (canonical + origin IP + livechat) — apakah ini benar-benar ≥2 kelas independen, atau satu kelas "infrastruktur bersama"? **Risiko single-signal-cluster**: jika canonical/IP/livechat dianggap satu keluarga, maka hanya ada 1 kelas kuat + 1 kelas penamaan. Perlu pemisahan kelas yang jelas (mis. kelas A: penamaan; kelas B: canonical; kelas C: livechat ID; kelas D: origin IP) agar ≥2 kelas independen terbukti.

**KLASTER_3 (Hal. 6)** — ✅ Didukung. ≥3 domain dengan ≥2 kelas sinyal, dedup rapi (10 domain seri + astoreisgood). Asalkan isu kelas independen di atas beres, ini kuat.

**KLASTER_10 (Hal. 6)** — ✅ Didukung secara jumlah. Ada 10 domain seri + astoreisgood = 11. **Catatan**: `astoreisgood.com` adalah **target canonical**, bukan domain seri spoof — pastikan tidak dihitung ganda sebagai "domain anggota klaster" jika aturan mensyaratkan domain seri. Jumlah domain seri murni = 10, jadi ambang tetap terpenuhi, tapi sebutkan eksplisit agar tidak dianggap inflasi.

**LEGAL_CLAIM (Hal. 9)** — ⚠️ Lemah. Dasar klaim: "lisensi, ToS, badge 18+, kontak resmi didokumentasikan". Di dossier hanya ada **kutipan klaim legal** ("resmi terpercaya", "mitra resmi SBOBET", "didirikan 2020"). **Tidak terlihat**: badge 18+, halaman ToS, nomor lisensi, atau kontak resmi yang eksplisit. Jika item ini mensyaratkan dokumentasi badge/ToS/kontak, bukti belum lengkap. Perkuat dengan screenshot badge 18+/footer ToS, atau sesuaikan dasar klaim.

---

## Catatan lintas-item
- **Konsistensi timestamp**: `found_at` 2026-12-06T01:09:47+07:00, header `Date` 2026-12-05 18:10:11 GMT (= 2026-12-06 01:10:11 WIB) — konsisten, selisih ~24 detik wajar.
- **Integritas**: pernyataan "tanpa modifikasi DOM" didukung metode pasif. Tidak ada NIK/HP mentah. ✅
- **AI disclosure**: tercantum jelas (deepseek via Netra) + klaim verifikasi manual. ✅
- **Baseline/tindakan**: belum ada tiket abuse — wajar untuk submit, tapi pastikan tidak diklaim sebagai "sudah dilaporkan".

## Rekomendasi prioritas
1. **LINK_ALT** — tambahkan bukti halaman link alternatif nyata, atau klarifikasi.
2. **KLASTER_SIG2** — pisahkan kelas sinyal agar ≥2 kelas independen terbukti (hindari single-signal-cluster).
3. **LEGAL_CLAIM** — lengkapi badge 18+/ToS/kontak atau turunkan cakupan.
4. **EVID_ACTIVE / EVID_FINGERPRINT** — tambahkan ASN, permalink arsip, dan framework/vendor bila diklaim.

Keputusan akhir tetap di tangan peserta.
