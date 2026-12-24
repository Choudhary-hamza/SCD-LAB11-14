"""WhatsApp channel, added without editing notifications.py (Lab 7 extensibility proof)."""

from notifications import NotificationChannel


class WhatsAppChannel(NotificationChannel):
    def send(self, recipient: str, message: str) -> None:
        print(f"[WHATSAPP] to {recipient}: {message}")
