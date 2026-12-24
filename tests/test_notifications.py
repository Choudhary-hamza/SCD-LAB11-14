import pytest

from notifications import EmailChannel, NotificationDispatcher, PushChannel, SMSChannel
from whatsapp import WhatsAppChannel


def test_every_channel_receives_the_message_in_order(capsys):
    channels = [EmailChannel(), SMSChannel(), PushChannel(), WhatsAppChannel()]
    NotificationDispatcher(channels).notify("a@b.com", "Hi")
    assert capsys.readouterr().out.splitlines() == [
        "[EMAIL] to a@b.com: Hi",
        "[SMS] to a@b.com: Hi",
        "[PUSH] to a@b.com: Hi",
        "[WHATSAPP] to a@b.com: Hi",
    ]


def test_failing_channel_does_not_stop_the_next_one(capsys):
    email = EmailChannel()
    failures = NotificationDispatcher([email, PushChannel()]).notify("no-at-sign", "Hi")
    assert "[PUSH] to no-at-sign: Hi" in capsys.readouterr().out
    assert [channel for channel, _ in failures] == [email]


def test_long_sms_is_rejected_not_cut():
    SMSChannel().send("0300", "x" * 160)
    with pytest.raises(ValueError, match="160"):
        SMSChannel().send("0300", "x" * 161)


@pytest.mark.parametrize("address", ["@", "a@", "@b.com", "a b@c.com", "a@b.com\nBcc: x@y.com"])
def test_bad_email_address_is_rejected(address):
    with pytest.raises(ValueError, match="invalid email"):
        EmailChannel().send(address, "Hi")


def test_dispatcher_needs_a_channel():
    with pytest.raises(ValueError, match="at least one channel"):
        NotificationDispatcher([])


def test_changing_the_original_list_does_not_change_the_dispatcher(capsys):
    channels = [PushChannel()]
    dispatcher = NotificationDispatcher(channels)
    channels.clear()
    dispatcher.notify("u1", "Hi")
    assert "[PUSH]" in capsys.readouterr().out
