# SCD-LAB11-14

## Overview

Campus Event notification system from Lab 7, documented, tested, reviewed and
run in CI for Labs 11-14. One dispatcher sends a message through every channel
it is given (email, SMS, push, WhatsApp). Delivery is simulated: messages are
printed, nothing is really sent.

| File | Purpose |
|---|---|
| `notifications.py` | Channel interface, three channels, dispatcher |
| `whatsapp.py` | Fourth channel, added without editing `notifications.py` |
| `registration.py` | Event registration rules |
| `discount.py` | Lab 12 function under test |
| `demo.py` | Runnable example |

## Installation

Needs Python 3.10 or newer and Git.

```
git clone https://github.com/Choudhary-hamza/SCD-LAB11-14.git
cd SCD-LAB11-14
python -m pip install -r requirements.txt
```

The modules use only the standard library; `requirements.txt` is for the tests.

## Usage

```
python demo.py
python -m pytest
```

## Examples

```python
from notifications import EmailChannel, NotificationDispatcher, SMSChannel

dispatcher = NotificationDispatcher([EmailChannel(), SMSChannel()])
failures = dispatcher.notify("student@example.com", "Seminar at 10:00")
print(failures)  # [] when every channel succeeded
```

To add a channel, subclass `NotificationChannel`, implement `send()`, and pass
an instance to the dispatcher. See `whatsapp.py`.

## API reference

| Class / function | Parameters | Returns | Raises |
|---|---|---|---|
| `NotificationChannel.send` (abstract) | `recipient: str, message: str` | `None` | Chosen by the channel |
| `EmailChannel.send` | `recipient: str, message: str` | `None` | `ValueError` if not `name@domain` |
| `SMSChannel.send` | `recipient: str, message: str` | `None` | `ValueError` over 160 characters |
| `PushChannel.send` | `recipient: str, message: str` | `None` | - |
| `WhatsAppChannel.send` | `recipient: str, message: str` | `None` | - |
| `NotificationDispatcher(...)` | `channels: list[NotificationChannel]` | - | `ValueError` if empty |
| `NotificationDispatcher.notify` | `recipient: str, message: str` | `list[tuple[NotificationChannel, Exception]]` | - (failures are returned) |
| `Event(...)` | `name: str, capacity: int` | - | `ValueError` if capacity < 1 |
| `Event.register` | `student_id: str` | `None` | `RegistrationError` |
| `apply_discount` | `price, percent` (untyped) | rounded number | `ValueError` outside 0-100 |
