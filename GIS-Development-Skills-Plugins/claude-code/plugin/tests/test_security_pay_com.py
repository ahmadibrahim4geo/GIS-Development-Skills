"""Deterministic offline tests for PAY-01..24, COM-01..18, FILE-01..14, RATE-01..08 & DEMO-01..10."""
from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, rel: str):
    import sys
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


checkout_mod = _load("checkout_sandbox", "examples/web-development/demo-checkout/checkout_sandbox.py")
contact_mod = _load("contact_upload_demo", "examples/web-development/demo-contact/contact_upload_demo.py")


class SecurityPaymentsAndContactTests(unittest.TestCase):
    def test_pay_server_price_authority_idempotency_hmac_and_replay_guard(self):
        eng = checkout_mod.SandboxPaymentEngine(webhook_secret="sandbox_secret_only")
        order = eng.create_checkout_intent("gis-workshop-seat", 2, "idem-001", client_price_hint=1)
        self.assertEqual(order["amount_minor"], 300000)
        self.assertEqual(order["currency"], "EGP")
        self.assertEqual(order["mode"], "DEMO_UNVERIFIED_PROVIDER")
        replay = eng.create_checkout_intent("gis-workshop-seat", 2, "idem-001")
        self.assertTrue(replay["idempotent_replay"])
        self.assertEqual(replay["order_id"], order["order_id"])

        payload = json.dumps({
            "event_id": "evt_1001", "order_id": order["order_id"],
            "amount_minor": 300000, "currency": "EGP", "type": "payment.succeeded",
        }).encode("utf-8")
        with self.assertRaises(PermissionError):
            eng.handle_webhook(payload, "deadbeef")
        ok = eng.handle_webhook(payload, eng.sign_webhook(payload))
        self.assertEqual(ok["order_status"], "PAID")
        dup = eng.handle_webhook(payload, eng.sign_webhook(payload))
        self.assertEqual(dup["status"], "duplicate_ignored")

        # Tampered amount mismatch rejected cleanly even with valid signature
        bad_order = eng.create_checkout_intent("pro-toolkit-license", 1, "idem-002")
        bad_payload = json.dumps({
            "event_id": "evt_1002", "order_id": bad_order["order_id"],
            "amount_minor": 100, "currency": "USD", "type": "payment.succeeded",
        }).encode("utf-8")
        with self.assertRaises(ValueError):
            eng.handle_webhook(bad_payload, eng.sign_webhook(bad_payload))

    def test_com_rate_limiting_validation_upload_quarantine_and_demo_boundaries(self):
        limiter = contact_mod.SlidingWindowRateLimiter(max_requests=2, window_seconds=60)
        ok1 = contact_mod.submit_contact_request(
            sender_ip="198.51.100.5", now_ts=100.0, limiter=limiter,
            name="Salma", email="salma@example.org", message="Need GeoJSON validation workflow help.",
            attachment_name="sample.geojson", attachment_bytes=b'{"type":"FeatureCollection","features":[]}',
        )
        self.assertEqual(ok1["http_status"], 201)
        self.assertEqual(ok1["malware_scan_status"], "NOT_RUN")
        self.assertEqual(ok1["mode"], "DEMO_UNVERIFIED_PROVIDER")

        bad_ext = contact_mod.submit_contact_request(
            sender_ip="198.51.100.5", now_ts=105.0, limiter=limiter,
            name="Salma", email="salma@example.org", message="Testing blocked double extension.",
            attachment_name="study.geojson.exe", attachment_bytes=b"MZ",
        )
        self.assertEqual(bad_ext["http_status"], 400)
        self.assertIn("double-extension-blocked", bad_ext["issues"])

        limited = contact_mod.submit_contact_request(
            sender_ip="198.51.100.5", now_ts=110.0, limiter=limiter,
            name="Salma", email="salma@example.org", message="Third request within 60s should rate limit.",
        )
        self.assertEqual(limited["http_status"], 429)


if __name__ == "__main__":
    unittest.main()
