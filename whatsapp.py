"""WhatsApp channel, added without editing notifications.py (Lab 7 extensibility proof)."""

from notifications import NotificationChannel


class WhatsAppChannel(NotificationChannel):
    """Simulated WhatsApp delivery."""

    def send(self, recipient: str, message: str) -> None:
        """Send by WhatsApp. The recipient is not validated."""
        print(f"[WHATSAPP] to {recipient}: {message}")
