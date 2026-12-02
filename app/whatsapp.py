import os
import re

from twilio.rest import Client


def _normalize_whatsapp_number(phone: str) -> str:
    """Return E.164-style digits with leading +, suitable for Twilio whatsapp: addresses."""
    raw = (phone or "").strip()
    if raw.lower().startswith("whatsapp:"):
        raw = raw.split(":", 1)[1].strip()
    digits = re.sub(r"[^\d+]", "", raw)
    if digits.startswith("00"):
        digits = "+" + digits[2:]
    if not digits.startswith("+"):
        digits = "+" + digits
    if len(re.sub(r"\D", "", digits)) < 10:
        raise RuntimeError("WhatsApp number looks invalid. Use international format, e.g. +919876543210")
    return digits


def send_whatsapp(to_phone: str, body: str) -> None:
    """Send a WhatsApp message via Twilio (sandbox or production sender)."""
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    from_number = os.getenv("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")

    if not account_sid or not auth_token:
        raise RuntimeError("TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN must be set in .env")

    to_e164 = _normalize_whatsapp_number(to_phone)
    if not from_number.startswith("whatsapp:"):
        from_number = f"whatsapp:{_normalize_whatsapp_number(from_number)}"

    # Twilio freeform WhatsApp/SMS concatenated body limit is 1600 characters
    max_len = 1550
    text = body if len(body) <= max_len else body[: max_len - 20].rstrip() + "\n\n...(truncated)"

    client = Client(account_sid, auth_token)
    try:
        client.messages.create(
            from_=from_number,
            to=f"whatsapp:{to_e164}",
            body=text,
        )
    except Exception as exc:
        raise RuntimeError(str(exc)) from exc
