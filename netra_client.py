"""Netra Runtime DeepSeek Uncensored client with rate-limiting and audit logging."""

from __future__ import annotations

import json
import os
import time
from collections import deque
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

import requests

from constants import NETRA_BASE_URL, NETRA_FALLBACK_URL, NETRA_MODEL

WIB = timezone(timedelta(hours=7))
TOOLKIT_DIR = Path(__file__).resolve().parent
DEFAULT_LOG_PATH = TOOLKIT_DIR / "logs" / "netra_usage.jsonl"


def _read_env_var(name: str) -> str:
    val = os.environ.get(name, "").strip()
    if val:
        return val
    env_file = TOOLKIT_DIR / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == name:
                cleaned = v.strip().strip('"').strip("'")
                if cleaned:
                    return cleaned
    return ""


def load_api_key(explicit_key: str | None = None) -> str:
    """Resolve NETRA_API_KEY from argument, environment, or local .env file."""
    if explicit_key and explicit_key.strip():
        return explicit_key.strip()
    found = _read_env_var("NETRA_API_KEY")
    if found:
        return found
    raise RuntimeError(
        "NETRA_API_KEY belum diset. Set environment variable NETRA_API_KEY "
        "atau isi di D:\\Lomba\\IMPHNEN\\toolkit\\.env (jangan dibagikan ke luar tim)."
    )


def load_base_url(explicit_url: str | None = None) -> str:
    """Resolve NETRA_BASE_URL from argument, environment/.env, or official Playbook default."""
    if explicit_url and explicit_url.strip():
        return explicit_url.strip().rstrip("/")
    return (_read_env_var("NETRA_BASE_URL") or NETRA_BASE_URL).rstrip("/")


class NetraClient:
    """OpenAI-compatible client for DeepSeek Uncensored via Netra Runtime."""

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        model: str = NETRA_MODEL,
        max_rpm: int = 25,
        log_path: Path = DEFAULT_LOG_PATH,
    ) -> None:
        self.api_key = load_api_key(api_key)
        self.base_url = load_base_url(base_url)
        self.model = model
        self.max_rpm = max(1, min(max_rpm, 30))
        self.log_path = log_path
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        self._timestamps: deque[float] = deque()

    def _wait_for_slot(self) -> None:
        now = time.monotonic()
        while self._timestamps and now - self._timestamps[0] >= 60.0:
            self._timestamps.popleft()
        if len(self._timestamps) >= self.max_rpm:
            sleep_for = 60.0 - (now - self._timestamps[0]) + 0.25
            if sleep_for > 0:
                time.sleep(sleep_for)
        self._timestamps.append(time.monotonic())

    def _append_log(self, entry: dict[str, Any]) -> None:
        with self.log_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, ensure_ascii=False) + "\n")

    def chat(
        self,
        task_name: str,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.2,
        max_tokens: int = 1600,
        retries: int = 8,
    ) -> dict[str, Any]:
        """Send chat completion request to Netra with 429 handling and audit logging."""
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        alt_base = NETRA_FALLBACK_URL if self.base_url != NETRA_FALLBACK_URL else NETRA_BASE_URL
        last_err: Exception | None = None
        for attempt in range(1, retries + 1):
            self._wait_for_slot()
            cur_base = self.base_url if (attempt % 2 == 1) else alt_base
            url = f"{cur_base}/chat/completions"
            ts_wib = datetime.now(WIB).isoformat(timespec="seconds")
            try:
                resp = requests.post(url, headers=headers, json=payload, timeout=90)
                if resp.status_code == 429:
                    retry_after = float(resp.headers.get("Retry-After", 3 * attempt))
                    self._append_log({
                        "timestamp": ts_wib,
                        "task": task_name,
                        "model": self.model,
                        "status": 429,
                        "attempt": attempt,
                        "note": f"Rate limited, waiting {retry_after}s",
                    })
                    time.sleep(retry_after)
                    continue
                resp.raise_for_status()
                data = resp.json()
                if "choices" not in data or not data["choices"]:
                    raise RuntimeError(f"Netra response missing 'choices': {str(data)[:220]}")
                content = data["choices"][0]["message"]["content"]
                usage = data.get("usage", {})
                self._append_log({
                    "timestamp": ts_wib,
                    "task": task_name,
                    "model": self.model,
                    "endpoint": cur_base,
                    "status": resp.status_code,
                    "usage": usage,
                    "prompt_preview": user_prompt[:220],
                    "response_preview": content[:220],
                })
                return {"content": content, "usage": usage, "timestamp": ts_wib, "model": self.model}
            except (requests.RequestException, RuntimeError, KeyError, IndexError, TypeError, ValueError) as exc:
                last_err = exc
                self._append_log({
                    "timestamp": ts_wib,
                    "task": task_name,
                    "model": self.model,
                    "status": getattr(getattr(exc, "response", None), "status_code", "ERR"),
                    "attempt": attempt,
                    "error": str(exc),
                })
                time.sleep(min(15, 3 * attempt))

        raise RuntimeError(f"Netra API gagal setelah {retries} percobaan: {last_err}")

    def analyze_evidence_text(self, seed_domain: str, raw_text: str, regex_hints: dict[str, Any]) -> dict[str, Any]:
        """Use DeepSeek Netra to classify page, extract verbatim quotes, and extract payment/legal info."""
        system_prompt = (
            "Anda adalah analis OSINT untuk Hackathon 303 (Pemberantasan Web Ilegal di Indonesia). "
            "Tugas Anda HANYA membantu mengekstrak fakta dari teks mentah halaman publik. "
            "ATURAN KETAT: (1) Jangan mengarang angka, nomor rekening, atau kutipan. "
            "(2) Semua kutipan harus persis (verbatim) ada di teks input karena panitia memverifikasi dari respons mentah. "
            "(3) Jangan menentukan skor lomba. (4) Jawab dalam JSON valid saja tanpa markdown."
        )
        user_prompt = json.dumps({
            "seed_domain": seed_domain,
            "regex_hints": regex_hints,
            "raw_text_excerpt": raw_text[:12000],
            "output_schema": {
                "suggested_category": "judol | penipuan | ilegal_lain | tidak_yakin",
                "confidence_reason": "Alasan singkat berbasis kutipan verbatim",
                "verbatim_quotes": ["kutipan persis dari teks"],
                "judol_elements": {
                    "promo_keywords": [],
                    "rtp_mentions": [],
                    "togel_markets": [],
                    "deposit_wd_cues": [],
                },
                "payment_instruments": [
                    {"method": "Bank/E-wallet/QRIS/VA", "detail": "", "account_name": "", "notes": ""}
                ],
                "legal_claims": [],
                "dossier_summary_id": "Ringkasan faktual 3-4 kalimat bahasa Indonesia untuk sampul dossier",
            },
        }, ensure_ascii=False)
        res = self.chat("analyze_evidence_text", system_prompt, user_prompt, temperature=0.1)
        parsed = _try_parse_json(res["content"])
        return {"raw": res["content"], "parsed": parsed, "usage": res["usage"], "timestamp": res["timestamp"]}

    def pre_audit_review(self, claims_json: dict[str, Any], dossier_text: str) -> dict[str, Any]:
        """Ask DeepSeek Netra to cross-check claims against dossier text and flag weak/unsupported claims."""
        system_prompt = (
            "Anda adalah reviewer pra-audit Hackathon 303. Periksa apakah setiap item_code pada claims.json "
            "benar-benar memiliki bukti pendukung pada teks dossier. Ingatkan bila ada klaim lemah, "
            "sinyal klaster tunggal, atau potensi pelanggaran aturan (seperti menyertakan NIK/HP korban mentah). "
            "Catatan: Anda tidak menentukan skor final; keputusan akhir tetap di tangan peserta."
        )
        user_prompt = json.dumps({
            "claims_json": claims_json,
            "dossier_excerpt": dossier_text[:14000],
        }, ensure_ascii=False)
        res = self.chat("pre_audit_review", system_prompt, user_prompt, temperature=0.15)
        return res

    def generate_keyword_variations(self, seed_topic: str, count: int = 15) -> dict[str, Any]:
        """Generate search keyword variations (allowed & rewarded in Handbook 4.2)."""
        system_prompt = (
            "Buat daftar variasi kata kunci pencarian OSINT bahasa Indonesia untuk menemukan situs ilegal "
            "(judol / penipuan digital / pinjol ilegal / investasi bodong) di mesin pencari atau Ad Library. "
            "Keluarkan JSON array string saja."
        )
        user_prompt = f"Topik awal: {seed_topic}. Jumlah variasi: {count}."
        res = self.chat("generate_keyword_variations", system_prompt, user_prompt, temperature=0.5, max_tokens=800)
        return {"raw": res["content"], "parsed": _try_parse_json(res["content"]), "timestamp": res["timestamp"]}


def _try_parse_json(text: str) -> Any:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        cleaned = "\n".join(lines).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end > start:
            try:
                return json.loads(cleaned[start : end + 1])
            except json.JSONDecodeError:
                pass
        return None
