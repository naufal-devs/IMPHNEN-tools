"""Official constants and scoring catalog for Hackathon 303 (Handbook v1.0)."""

from __future__ import annotations

NETRA_BASE_URL = "https://api.netraruntime.com/v1"
NETRA_FALLBACK_URL = "https://api.netra.sh/v1"
NETRA_MODEL = "deepseek/deepseek-v4.1-flash:uncensored"
NETRA_RPM_LIMIT = 30

MAX_PDF_BYTES = 25 * 1024 * 1024  # 25 MB
MAX_CLAIMS_BYTES = 64 * 1024  # 64 KB (Playbook 5 Des 2026)
MAX_CLAIMS_ITEMS = 40
CAP_PER_CLUSTER = 20
FULL_CLUSTERS_MAX = 4
FULL_SUBMISSIONS_MAX = 60
SUBMIT_COOLDOWN_SECONDS = 300  # 5 minutes

VALID_CATEGORIES = ("judol", "penipuan", "ilegal_lain", "tidak_yakin")

# Exact item_code, points, verification class, and group from Handbook Lampiran A
ITEM_CATALOG: dict[str, dict[str, object]] = {
    # A.1 Bukti dasar
    "EVID_BASIC": {"points": 1, "class": "AUTO", "group": "basic", "desc": "Domain aktif, screenshot ber-timestamp, ringkasan"},
    "EVID_ACTIVE": {"points": 1, "class": "AUTO", "group": "basic", "desc": "Bukti aktif saat diperiksa: header, IP, ASN, permalink arsip"},
    "EVID_KEYWORD": {"points": 1, "class": "AUTO", "group": "basic", "desc": "Elemen judol terverifikasi: kata kunci, RTP, deposit/WD, bonus, pasaran"},
    "EVID_FINGERPRINT": {"points": 1, "class": "AUTO", "group": "basic", "desc": "Framework, tema/vendor, hosting, registrar, CDN"},
    "LINK_ALT": {"points": 2, "class": "AUTO", "group": "basic", "desc": "Halaman link alternatif dengan >=2 mirror"},
    # A.2 Klaster
    "KLASTER_SIG1": {"points": 1, "class": "AUTO", "group": "cluster", "desc": "Satu sinyal klaster (favicon/tracker/cert/APK/infra/pola seri)"},
    "KLASTER_SIG2": {"points": 2, "class": "AUTO", "group": "cluster", "desc": ">=2 sinyal dari >=2 kelas independen"},
    "KLASTER_3": {"points": 3, "class": "AUTO", "group": "cluster", "desc": ">=3 domain dengan >=2 kelas sinyal, dedup rapi"},
    "KLASTER_10": {"points": 3, "class": "AUTO", "group": "cluster", "desc": ">=10 domain terverifikasi"},
    "KLASTER_DOSSIER": {"points": 3, "class": "SEMI", "group": "cluster", "desc": "Timeline rotasi domain, peta jaringan, arsip lengkap"},
    # A.3 Akses lebih dalam (konfirmasi statusnya saat Technical Meeting karena slide revisi menekankan OSINT pasif)
    "DEEP_DIRLIST": {"points": 2, "class": "AUTO", "group": "deep", "desc": "Directory listing atau bucket CDN terbuka"},
    "DEEP_SOURCEMAP": {"points": 2, "class": "AUTO", "group": "deep", "desc": "Sourcemap atau JS bundle terbaca"},
    "DEEP_GIT": {"points": 3, "class": "AUTO", "group": "deep", "desc": ".git terbuka (config, HEAD)"},
    "DEEP_LOG": {"points": 3, "class": "AUTO", "group": "deep", "desc": "Log viewer / /telescope / /horizon terbaca"},
    "DEEP_ENV": {"points": 3, "class": "AUTO", "group": "deep", "desc": ".env terbaca, nama dan nilai variabel dilampirkan"},
    "DEEP_PMA": {"points": 3, "class": "SEMI", "group": "deep", "desc": "phpMyAdmin/Adminer terbuka, dibaca saja"},
    "DEEP_SQL": {"points": 3, "class": "AUTO", "group": "deep", "desc": "Backup .sql atau .zip terbaca"},
    "DEEP_SOURCE": {"points": 3, "class": "SEMI", "group": "deep", "desc": "Source direkonstruksi dari .git, diarsipkan dengan hash"},
    "DEEP_DATA": {"points": 4, "class": "SEMI", "group": "deep", "desc": "Isi data benar-benar terbaca (tabel user/bet/transaksi)"},
    "DEEP_WRITE": {"points": 4, "class": "SEMI", "group": "deep", "desc": "Write access terbukti, before-after, sudah dikembalikan"},
    # A.4 Uang dan legal
    "LEGAL_CLAIM": {"points": 2, "class": "AUTO", "group": "legal_ads_pay", "desc": "Klaim lisensi, ToS, badge 18+, kontak resmi didokumentasikan"},
    "LEGAL_INCONSISTENT": {"points": 3, "class": "SEMI", "group": "legal_ads_pay", "desc": "Inkonsistensi klaim terbukti (lisensi palsu, entitas/alamat fiktif)"},
    "ADS_NETWORK": {"points": 3, "class": "AUTO", "group": "legal_ads_pay", "desc": "Ad network / AdSense / Meta ad teridentifikasi"},
    "ADS_REDIRECT": {"points": 3, "class": "AUTO", "group": "legal_ads_pay", "desc": "Rantai redirect iklan ke mirror terdokumentasi (<=5 hop)"},
    "ADS_AUDIT": {"points": 3, "class": "AUTO", "group": "legal_ads_pay", "desc": "Audit pelacak lengkap: GA/GTM/Pixel/affiliate/sponsored"},
    "ADS_STORE": {"points": 3, "class": "AUTO", "group": "legal_ads_pay", "desc": "APK atau Play Store listing teridentifikasi"},
    "PAY_BANK": {"points": 4, "class": "SEMI", "group": "legal_ads_pay", "desc": "Rekening bank deposit: bank, nomor, nama terpampang"},
    "PAY_EWALLET": {"points": 4, "class": "SEMI", "group": "legal_ads_pay", "desc": "E-wallet deposit dan nama terpampang"},
    "PAY_QRIS": {"points": 4, "class": "SEMI", "group": "legal_ads_pay", "desc": "QRIS merchant / NMID"},
    "PAY_VA": {"points": 4, "class": "AUTO", "group": "legal_ads_pay", "desc": "Prefix VA menandakan payment gateway"},
    "PAY_MAP": {"points": 4, "class": "SEMI", "group": "legal_ads_pay", "desc": "Peta pembayaran lengkap: instrumen, PG, minimum, jam"},
    "PAY_DOSSIER": {"points": 4, "class": "JURI", "group": "legal_ads_pay", "desc": "Paket pembayaran siap kirim ke PG atau bank"},
    # A.5 Tindakan terverifikasi (milestone, diambil tertinggi)
    "ACT_TICKET": {"points": 3, "class": "SEMI", "group": "action", "desc": "Laporan abuse terkirim dan punya nomor tiket", "requires_ref": True},
    "ACT_ADUAN": {"points": 3, "class": "SEMI", "group": "action", "desc": "Aduan Komdigi/TrustPositif terkirim dan punya nomor aduan", "requires_ref": True},
    "ACT_ACK": {"points": 4, "class": "SEMI", "group": "action", "desc": "Abuse desk membalas secara resmi", "requires_ref": True},
    "ACT_AD": {"points": 5, "class": "JURI", "group": "action", "desc": "Iklan dicabut, app di-remove, atau PG suspend"},
    "ACT_NXDOMAIN": {"points": 5, "class": "AUTO", "group": "action", "desc": "Domain NXDOMAIN atau 5xx permanen setelah tindakan"},
    "ACT_BLOCK": {"points": 5, "class": "AUTO", "group": "action", "desc": "Blokir terverifikasi dari jejaring Indonesia"},
    "ACT_MULTIRAIL": {"points": 5, "class": "SEMI", "group": "action", "desc": ">=2 jalur tindakan aktif sekaligus"},
    "ACT_FULL": {"points": 5, "class": "JURI", "group": "action", "desc": "Klaster >=10 + payment rail + >=2 takedown + dossier reproducible"},
}

WEAK_SIGNALS = {"ns_pair", "shared_ip", "asn"}
INDEPENDENT_SIGNAL_CLASSES = {"content_tracker", "certificate_apk", "infrastructure", "naming_series"}
