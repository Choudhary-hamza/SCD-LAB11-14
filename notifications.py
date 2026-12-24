"""Multi-channel notifications for the Campus Event system (Lab 7, Strategy pattern)."""

import logging
import re
from abc import ABC, abstractmethod

EMAIL = re.compile(r"[^@\s]+@[^@\s]+")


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
            ValueError: If recipient is not "name@domain" without spaces or line
                breaks. Whether the address exists is not checked.
        """
        if not EMAIL.fullmatch(recipient):
            raise ValueError(f"invalid email address: {recipient!r}")
        print(f"[EMAIL] to {recipient}: {message}")


class SMSChannel(NotificationChannel):
    """Simulated SMS delivery, limited to one 160-character segment."""

    MAX_LENGTH = 160

    def send(self, recipient: str, message: str) -> None:
        """Send by SMS.

        Raises:
            ValueError: If message is longer than MAX_LENGTH; it is never cut.
        """
        if len(message) > self.MAX_LENGTH:
            raise ValueError(f"SMS is longer than {self.MAX_LENGTH} characters")
        print(f"[SMS] to {recipient}: {message}")


class PushChannel(NotificationChannel):
    """Simulated push delivery."""

    def send(self, recipient: str, message: str) -> None:
        """Send as a push notification. The recipient is not validated."""
        print(f"[PUSH] to {recipient}: {message}")


class NotificationDispatcher:
    """Sends one notification through every configured channel."""

    def __init__(self, channels: list[NotificationChannel]) -> None:
        """Copy the channels; they are used in list order.

        Raises:
            ValueError: If channels is empty, because nothing would ever be sent.
        """
        if not channels:
            raise ValueError("at least one channel is required")
        self._channels = list(channels)

    def notify(
        self, recipient: str, message: str
    ) -> list[tuple[NotificationChannel, Exception]]:
        """Send the message through all channels, in order.

        One failing channel does not stop the others. Failures are logged and
        returned, not raised, so the caller must check the result.

        Args:
            recipient: Passed unchanged to every channel.
            message: Passed unchanged to every channel.

        Returns:
            A (channel, exception) pair per failure; empty if all succeeded.
        """
        failures = []
        for ch in self._channels:
            try:
                ch.send(recipient, message)
            except Exception as error:  # channels may raise any type
                logging.exception("%s failed", type(ch).__name__)
                failures.append((ch, error))
        return failures
