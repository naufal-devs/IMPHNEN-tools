# QA Guardrails & Anti-Regression Rules (Hackathon 303 Toolkit)

Peraturan wajib untuk AI maupun tim sebelum menyetujui paket `dossier.pdf` + `claims.json` sebagai siap submit. Seluruh pemeriksaan di bawah sudah otomatis ditegakkan oleh `dossier_builder.py` dan `validate_submission.py`.

---

## 1. Sinkronisasi Bukti Fisik di `evidence_page` (Zero Empty/Mismatched Claims)
1. **Screenshot & `EVID_BASIC` harus satu halaman:** Halaman `[SEC:ACTIVE]` tempat `EVID_BASIC` menunjuk wajib memuat gambar screenshot beranda ber-timestamp & URL (tidak terdorong ke halaman berikutnya).
2. **Nol halaman PDF tanpa text layer:** Seluruh halaman `dossier.pdf` harus memiliki text layer yang dapat dicari/di-copy.
3. **`ADS_REDIRECT` wajib memuat rantai hop nyata:** Dilarang mengklaim `ADS_REDIRECT` jika `[SEC:ADS]` hanya berisi beranda HTTP 200; kolom `Redirect Hops` harus memuat rantai nyata (`301`/`302 ->`).
4. **Jangan klaim `PAY_*` di balik login:** Jika halaman `/deposit` mewajibkan login untuk menampilkan nomor/nama rekening, `PAY_BANK` / `PAY_EWALLET` tidak boleh diklaim.
5. **Verifikasi link APK / Play Store (`HTTP 200`):** Jangan klaim link store yang berstatus `404 Not Found`.

## 2. Tabel Klaster (`[SEC:CLUSTER]`) Wajib Memuat Nilai Bukti Konkret Per Domain
1. Setiap baris anggota klaster (`eTLD+1`) wajib menampilkan kolom **`Nilai Bukti Konkret`** (contoh: ID `GA`/`GTM`/`Pixel`, target `rel="canonical"`, rantai `301`/`302`, tautan `.apk` identik, atau `TLS SAN`/`crt.sh`), bukan teks kelas sinyal yang seragam tanpa nilai.
2. Tetap wajib memenuhi `>= 2` kelas sinyal independen (dilarang mengandalkan `ns_pair`, `shared_ip`, atau `asn` saja).

## 3. Verifikasi Metadata Resmi & AI Wajib Netra
1. Ganti seluruh placeholder (`Tim Latihan`, `LATIHAN-*`, `ketua@example.com`) dengan `--team` dan `--contact` resmi tim sebelum submit.
2. `found_at` wajib ISO 8601 dengan zona waktu (`+07:00`) dan berumur `<= 24 jam` saat waktu submit (jalankan ulang `--with-ai --ask-ai` tepat pada hari kompetisi).
3. Wajib ada panggilan nyata ke `deepseek/deepseek-v4.1-flash:uncensored` via `https://api.netraruntime.com/v1` (`NETRA_API_KEY` diambil di `/hackaton-anti-judol/tim`, disimpan di `.env` lokal, **dilarang** di-commit atau dibagikan). `ai_used` wajib menyebut `deepseek` (maks 64 KB & 40 item di `claims.json`).

## 4. Validasi Wajib Sesudah Build
Jalankan validator dengan urutan argumen **`claims.json` dulu, lalu `dossier.pdf`**:
```powershell
python -u validate_submission.py <path\claims.json> <path\dossier.pdf> --ask-ai
```

## 5. Anti-Duplikat & Pembagian Klaster vs Independen
1. **1 Klaster = 1 Submission.** Pisahkan kandidat yang sudah punya pasangan/sinyal klaster (`01_ada_klaster`) dari domain tunggal independen (`02_independen`), dan cek silang `eTLD+1`, tracker, APK, dan favicon agar tidak menumpuk submission dari klaster yang sama.
3. **Jeda 5 menit berlaku pada setiap kiriman (baru maupun update, maks 5 update/seed)** sesuai Playbook Peserta 5 Des 2026: selalu periksa kotak `Diabaikan` di preview submit sebelum menekan tombol kirim.

## 6. Disiplin Lingkungan & Keamanan Mutlak
1. **Dilarang keras** memprobe pasif, memindai, maupun melaporkan domain `.go.id` / `.mil.id`.
2. **Privasi Repo:** `.gitignore` memblokir `.env`, `cases/`, `logs/`, `targets.csv`, `*.pdf`, `*.png`. Jangan pernah memakai `git add -f` pada data temuan atau API key.
3. Di Windows PowerShell 5.1 gunakan `;` dan cek `$LASTEXITCODE` (jangan pakai `&&`), serta jalankan proses berat/browser secara berurutan 1-per-1 agar perangkat tetap stabil.
