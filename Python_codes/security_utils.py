"""
security_utils.py - DPDP Act 2023 PII Scrubbing, MFA Fernet Encryption,
Distributed Redis/In-Memory Rate Limiting, and XAI Helpers.
"""

import os
import re
import time
import uuid
import base64
import hashlib
from collections import defaultdict
from fastapi import HTTPException
from cryptography.fernet import Fernet

# ── 1. DPDP Act 2023 PII Scrubbing & Masking ──────────────────────────────────

def _scrub_pii(text: str, scrub_aadhaar: bool = True) -> str:
    """Redacts Aadhaar (optional for UTR fields), 16-digit cards, and PAN before DB write."""
    if not text:
        return text
    if scrub_aadhaar:
        text = re.sub(r'\b[2-9]\d{11}\b', '[AADHAAR-REDACTED]', text)
    text = re.sub(r'\b[3-6]\d{15}\b', '[CARD-REDACTED]', text)
    text = re.sub(r'\b[A-Z]{5}[0-9]{4}[A-Z]\b', '[PAN-REDACTED]', text)
    return text


def mask_pii_data(text: str, mask_aadhaar: bool = True):
    """Masks 16-digit card numbers, 12-digit Aadhaar (optional for UTRs), and PAN."""
    if not text:
        return text, False
    masked = text
    found = False

    # 1. 16-digit Card numbers FIRST
    card_pat = r'\b(?:\d{4}[\s-]?){3}(\d{4})\b'
    if re.search(card_pat, masked):
        found = True
        masked = re.sub(card_pat, r'****-****-****-\1', masked)

    # 2. 12-digit Aadhaar pattern (skip for dedicated UTR/reference_id fields)
    if mask_aadhaar:
        aadhaar_pat = r'\b\d{4}[\s-]\d{4}[\s-]\d{4}\b|\b\d{12}\b'
        if re.search(aadhaar_pat, masked):
            found = True
            masked = re.sub(aadhaar_pat, lambda m: f"XXXX-XXXX-{m.group(0)[-4:]}", masked)

    # 3. 10-character PAN format
    pan_pat = r'(?i)\b[A-Z]{5}(\d{4})[A-Z]\b'
    if re.search(pan_pat, masked):
        found = True
        masked = re.sub(pan_pat, lambda m: f"XXXXX{m.group(1)}X", masked)

    return masked, found


# ── 2. TOTP MFA Secret Encryption at Rest (Fernet AES) ────────────────────────

_DEFAULT_FERNET_KEY = base64.urlsafe_b64encode(hashlib.sha256(b"grievanceiq_totp_fernet_secret_salt_2026").digest())
_FERNET_KEY = os.environ.get("FERNET_KEY", _DEFAULT_FERNET_KEY.decode()).encode()
try:
    _fernet = Fernet(_FERNET_KEY)
except Exception:
    _fernet = Fernet(_DEFAULT_FERNET_KEY)


def encrypt_mfa_secret(s: str) -> str:
    if not s or not _fernet:
        return s
    if s.startswith("gAAAAA"):
        return s
    return _fernet.encrypt(s.encode()).decode()


def decrypt_mfa_secret(s: str) -> str:
    if not s or not _fernet:
        return s
    try:
        return _fernet.decrypt(s.encode()).decode()
    except Exception:
        return s


# ── 3. Sliding-Window Rate Limiter (Redis + In-Memory Fallback) ───────────────

REDIS_URL = os.environ.get("REDIS_URL", "").strip()
_redis_client = None
if REDIS_URL:
    try:
        import redis
        _redis_client = redis.from_url(REDIS_URL, decode_responses=True)
        _redis_client.ping()
    except Exception:
        _redis_client = None

_rate_store = defaultdict(list)


def _rate_check(key: str, max_calls: int, window_seconds: int):
    now = time.time()
    if _redis_client:
        try:
            rkey = f"rate:{key}"
            pipe = _redis_client.pipeline()
            pipe.zremrangebyscore(rkey, 0, now - window_seconds)
            pipe.zcard(rkey)
            pipe.zadd(rkey, {str(now): now})
            pipe.expire(rkey, window_seconds)
            _, count, _, _ = pipe.execute()
            if count >= max_calls:
                raise HTTPException(status_code=429, detail=f"Rate limit exceeded. Max {max_calls} requests per {window_seconds}s.")
            return
        except HTTPException:
            raise
        except Exception:
            pass

    calls = [t for t in _rate_store[key] if now - t < window_seconds]
    if len(calls) >= max_calls:
        raise HTTPException(status_code=429, detail=f"Rate limit exceeded. Max {max_calls} requests per {window_seconds}s.")
    calls.append(now)
    _rate_store[key] = calls


# ── 4. NLP Urgency & XAI Attribution Helpers ──────────────────────────────────

def detect_distress_and_urgency(text: str, service_type: str = ""):
    combined = f"{service_type} {text}".lower()
    urgent_keywords = [
        "fraud", "scam", "unauthorized", "stolen", "cheated", "hacked", "loot",
        "blackmail", "theft", "swindled", "cybercrime", "phishing", "cloned",
        "धोखा", "चोरी", "अवैध", "तातडी", "फसवणूक", "ब्लॉक", "urgent", "emergency"
    ]
    detected = [kw for kw in urgent_keywords if kw in combined]
    return len(detected) > 0, detected


def extract_xai_keywords(text: str, category: str):
    if not text:
        return []
    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
    stop_words = {"this", "that", "with", "from", "have", "been", "were", "what", "bank", "your", "account", "please", "help", "xxxx", "card"}
    candidates = [w for w in words if w not in stop_words and not w.startswith('xxxx')]
    freq = {}
    for c in candidates:
        freq[c] = freq.get(c, 0) + 1
    sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:6]
    return [{"word": k, "weight": round(min(0.95, 0.45 + (v * 0.15)), 2)} for k, v in sorted_items]


# ── 5. Secure Upload Validator (Extension + Magic Bytes + 10MB Cap + UUID) ────

ALLOWED_UPLOAD_EXT = {".pdf", ".png", ".jpg", ".jpeg", ".gif", ".bmp"}
MAGIC_SIGNATURES = {
    ".pdf": (b"%PDF-",),
    ".png": (b"\x89PNG\r\n\x1a\n",),
    ".jpg": (b"\xff\xd8\xff",),
    ".jpeg": (b"\xff\xd8\xff",),
    ".gif": (b"GIF87a", b"GIF89a"),
    ".bmp": (b"BM",),
}
MAX_UPLOAD_BYTES = 10 * 1024 * 1024  # 10 MB


def validate_and_save_upload(upload_file, upload_dir: str, prefix: str = ""):
    """Validates extension, magic-byte header, and 10MB cap before saving with UUID filename."""
    ext = os.path.splitext(upload_file.filename or "")[1].lower()
    if ext not in ALLOWED_UPLOAD_EXT:
        raise HTTPException(status_code=400, detail=f"File type '{ext}' not permitted. Only PDF and images allowed.")

    upload_file.file.seek(0)
    data = upload_file.file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="Uploaded file exceeds 10 MB security limit.")
    if not any(data.startswith(sig) for sig in MAGIC_SIGNATURES.get(ext, ())):
        raise HTTPException(status_code=400, detail=f"File content does not match '{ext}' magic-byte signature.")

    os.makedirs(upload_dir, exist_ok=True)
    filename = f"{prefix}{uuid.uuid4().hex}{ext}"
    saved_path = os.path.join(upload_dir, filename)
    with open(saved_path, "wb") as buf:
        buf.write(data)
    return filename, saved_path
