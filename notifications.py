"""Multi-channel notifications for the Campus Event system (Lab 7, Strategy pattern)."""

from abc import ABC, abstractmethod


class NotificationChannel(ABC):
    """Interface every channel implements, so the dispatcher never needs to know the type."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Deliver one message.

        Args:
            recipient: Address in the format this channel expects.
            message: Plain text to deliver.

        Raises:
            Exception: Any delivery failure; each channel chooses its own type.
        """


class EmailChannel(NotificationChannel):
    """Simulated email delivery (prints instead of contacting a mail server)."""

    def send(self, recipient: str, message: str) -> None:
        """Send by email.

        Raises:
            ValueError: If recipient has no "@". This is the only format check made.
        """
        if "@" not in recipient:
            raise ValueError(f"invalid email address: {recipient}")
        print(f"[EMAIL] to {recipient}: {message}")


class SMSChannel(NotificationChannel):
    """Simulated SMS delivery, limited to one 160-character segment."""

    MAX_LENGTH = 160

    def send(self, recipient: str, message: str) -> None:
        """Send by SMS. Text past MAX_LENGTH is cut off without any warning."""
        print(f"[SMS] to {recipient}: {message[: self.MAX_LENGTH]}")


class PushChannel(NotificationChannel):
    """Simulated push delivery."""

    def send(self, recipient: str, message: str) -> None:
        """Send as a push notification. The recipient is not validated."""
        print(f"[PUSH] to {recipient}: {message}")


class NotificationDispatcher:
    """Sends one notification through every configured channel."""

    def __init__(self, channels: list[NotificationChannel]) -> None:
        """Store the channels; they are used in list order."""
        self._channels = channels

    def notify(self, recipient: str, message: str) -> None:
        """Send the message through all channels, in order.

        A channel failure is the channel's own responsibility to handle: an
        exception from send() is not caught here, so later channels do not run.

        Args:
            recipient: Passed unchanged to every channel.
            message: Passed unchanged to every channel.

        Raises:
            Exception: Whatever the first failing channel raised.
        """
        for ch in self._channels:
            ch.send(recipient, message)
