"""Deterministic offline checkout, minor-unit ledger, HMAC webhook & rate-limit demo (PAY-01..24 / DEMO-01..10)."""
from __future__ import annotations

import hashlib
import hmac
import json
import secrets
from dataclasses import dataclass, field


SERVER_CATALOG_MINOR = {
    "gis-workshop-seat": {"amount_minor": 150000, "currency": "EGP", "title": "GIS Engineering Workshop Seat"},
    "pro-toolkit-license": {"amount_minor": 4900, "currency": "USD", "title": "Toolkit Pro License"},
}


@dataclass
class SandboxPaymentEngine:
    webhook_secret: str
    mode: str = "DEMO_UNVERIFIED_PROVIDER"
    orders: dict[str, dict] = field(default_factory=dict)
    idempotency_index: dict[str, str] = field(default_factory=dict)
    processed_events: set[str] = field(default_factory=set)

    def create_checkout_intent(self, sku: str, quantity: int, idempotency_key: str, *, client_price_hint: int | None = None) -> dict:
        """Compute total strictly from trusted server catalog; ignore client-submitted prices."""
        if sku not in SERVER_CATALOG_MINOR or quantity < 1 or quantity > 100 or not idempotency_key.strip():
            raise ValueError("Invalid SKU, quantity, or idempotency key")
        if idempotency_key in self.idempotency_index:
            existing_id = self.idempotency_index[idempotency_key]
            return {**self.orders[existing_id], "idempotent_replay": True}
        item = SERVER_CATALOG_MINOR[sku]
        total_minor = item["amount_minor"] * quantity  # intentionally ignores client_price_hint
        order_id = f"ord_{secrets.token_hex(6)}"
        order = {
            "order_id": order_id,
            "sku": sku,
            "quantity": quantity,
            "amount_minor": total_minor,
            "currency": item["currency"],
            "status": "PENDING",
            "mode": self.mode,
            "idempotent_replay": False,
        }
        self.orders[order_id] = order
        self.idempotency_index[idempotency_key] = order_id
        return order

    def sign_webhook(self, payload_bytes: bytes) -> str:
        return hmac.new(self.webhook_secret.encode("utf-8"), payload_bytes, hashlib.sha256).hexdigest()

    def handle_webhook(self, payload_bytes: bytes, signature_hex: str) -> dict:
        expected = self.sign_webhook(payload_bytes)
        if not hmac.compare_digest(expected, (signature_hex or "").strip().lower()):
            raise PermissionError("Invalid webhook HMAC signature")
        event = json.loads(payload_bytes.decode("utf-8"))
        event_id = event["event_id"]
        if event_id in self.processed_events:
            return {"status": "duplicate_ignored", "event_id": event_id, "mode": self.mode}
        order_id = event["order_id"]
        order = self.orders.get(order_id)
        if not order:
            raise KeyError("Unknown order_id")
        if int(event["amount_minor"]) != order["amount_minor"] or event["currency"] != order["currency"]:
            raise ValueError("Ledger amount/currency mismatch")
        if event["type"] == "payment.succeeded" and order["status"] == "PENDING":
            order["status"] = "PAID"
        elif event["type"] == "payment.failed" and order["status"] == "PENDING":
            order["status"] = "FAILED"
        else:
            raise ValueError("Invalid payment state transition")
        self.processed_events.add(event_id)
        return {"status": "processed", "order_id": order_id, "order_status": order["status"], "mode": self.mode}
