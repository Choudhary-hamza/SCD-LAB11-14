"""Multi-channel notifications for the Campus Event system (Lab 7, Strategy pattern)."""

from abc import ABC, abstractmethod


class NotificationChannel(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> None: ...


class EmailChannel(NotificationChannel):
    def send(self, recipient: str, message: str) -> None:
        if "@" not in recipient:
            raise ValueError(f"invalid email address: {recipient}")
        print(f"[EMAIL] to {recipient}: {message}")


class SMSChannel(NotificationChannel):
    MAX_LENGTH = 160

    def send(self, recipient: str, message: str) -> None:
        # trim the message
        print(f"[SMS] to {recipient}: {message[: self.MAX_LENGTH]}")


class PushChannel(NotificationChannel):
    def send(self, recipient: str, message: str) -> None:
        print(f"[PUSH] to {recipient}: {message}")


class NotificationDispatcher:
    def __init__(self, channels: list[NotificationChannel]) -> None:
        self._channels = channels

    def notify(self, recipient: str, message: str) -> None:
        # loop through channels
        for ch in self._channels:
            ch.send(recipient, message)
