import csv
from pathlib import Path

import pytest

from registration import Event, RegistrationError

ROWS = list(csv.DictReader(Path(__file__).with_name("registrations.csv").open(encoding="utf-8")))


def test_scenarios_in_order():
    event = Event("AI Seminar", capacity=3)
    actual = []
    for row in ROWS:
        try:
            event.register(row["student_id"])
            actual.append("ok")
        except RegistrationError as error:
            actual.append(str(error))
    assert actual == [row["expected"] for row in ROWS]
    assert event.attendees == ["FA23-BSE-001", "FA23-BSE-002", "SP24-BCS-999"]


def test_capacity_must_be_positive():
    assert Event("Tiny", 1).capacity == 1
    with pytest.raises(ValueError, match="at least 1"):
        Event("Nobody", 0)
