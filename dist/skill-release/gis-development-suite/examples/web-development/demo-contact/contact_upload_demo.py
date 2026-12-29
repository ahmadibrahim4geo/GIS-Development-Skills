"""Deterministic offline contact/support rate-limiter & upload quarantine sandbox (COM-01..18, FILE-01..14)."""
from __future__ import annotations

import secrets
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import security_guardian  # noqa: E402


class SlidingWindowRateLimiter:
    def __init__(self, max_requests: int = 5, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits: dict[str, deque[float]] = {}

    def allow(self, key: str, now_ts: float) -> tuple[bool, int]:
        bucket = self._hits.setdefault(key, deque())
        cutoff = now_ts - self.window_seconds
        while bucket and bucket[0] <= cutoff:
            bucket.popleft()
        if len(bucket) >= self.max_requests:
            retry_after = max(1, int(bucket[0] + self.window_seconds - now_ts) + 1)
            return False, retry_after
        bucket.append(now_ts)
        return True, 0


def submit_contact_request(
    *,
    sender_ip: str,
    now_ts: float,
    limiter: SlidingWindowRateLimiter,
    name: str,
    email: str,
    message: str,
    attachment_name: str | None = None,
    attachment_bytes: bytes = b"",
    honeypot: str = "",
) -> dict:
    if honeypot:
        return {"http_status": 400, "error": "spam_detected", "mode": "DEMO_UNVERIFIED_PROVIDER"}
    allowed, retry = limiter.allow(f"contact:{sender_ip}", now_ts)
    if not allowed:
        return {"http_status": 429, "error": "rate_limited", "retry_after_seconds": retry, "mode": "DEMO_UNVERIFIED_PROVIDER"}
    if not name.strip() or "@" not in email or "." not in email.split("@")[-1] or len(message.strip()) < 10:
        return {"http_status": 422, "error": "validation_failed", "mode": "DEMO_UNVERIFIED_PROVIDER"}
    if attachment_name:
        scan = security_guardian.inspect_upload_candidate(attachment_name, attachment_bytes)
        if scan["status"] != "pass":
            return {"http_status": 400, "error": "unsafe_attachment", "issues": scan["issues"], "mode": "DEMO_UNVERIFIED_PROVIDER"}
    return {
        "http_status": 201,
        "reference_id": f"sup_{secrets.token_hex(5)}",
        "malware_scan_status": "NOT_RUN",
        "mode": "DEMO_UNVERIFIED_PROVIDER",
        "note": "Offline simulation only; no live email or SaaS ticket created.",
    }
