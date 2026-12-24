"""Event registration for the Campus Event system."""

import re

STUDENT_ID = re.compile(r"(FA|SP)[0-9]{2}-[A-Z]{3}-[0-9]{3}")


class RegistrationError(Exception):
    """A registration was refused; the message says why."""


class Event:
    """An event with a fixed number of seats."""

    def __init__(self, name: str, capacity: int) -> None:
        """Create an empty event.

        Raises:
            ValueError: If capacity is below 1.
        """
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self.name = name
        self.capacity = capacity
        self.attendees: list[str] = []

    def register(self, student_id: str) -> None:
        """Reserve one seat.

        Args:
            student_id: Upper-case ID such as "FA23-BSE-001".

        Raises:
            RegistrationError: If the ID is malformed, already registered, or the
                event is full. Checks run in that order.
        """
        if not STUDENT_ID.fullmatch(student_id):
            raise RegistrationError("malformed student ID")
        if student_id in self.attendees:
            raise RegistrationError("already registered")
        if len(self.attendees) >= self.capacity:
            raise RegistrationError("event is full")
        self.attendees.append(student_id)
