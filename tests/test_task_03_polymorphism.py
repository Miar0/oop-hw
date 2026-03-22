import pytest
from src.task_03_polymorphism import (
    Notification, EmailNotification, SMSNotification, PushNotification, send_all
)


def test_email_send_format():
    n = EmailNotification("bob@example.com", "Hello there", "Greeting")
    assert n.send() == "Email to bob@example.com: [Greeting] Hello there"


def test_sms_send_short_message():
    n = SMSNotification("555-1234", "Hello!")
    assert n.send() == "SMS to 555-1234: Hello!"


def test_sms_send_too_long_raises():
    long_msg = "x" * 161
    n = SMSNotification("555-1234", long_msg)
    with pytest.raises(ValueError, match="SMS too long"):
        n.send()


def test_push_send_format():
    n = PushNotification("alice", "You have a new message", "MyApp")
    assert n.send() == "[MyApp] Push to alice: You have a new message"


def test_get_preview_short_message():
    n = SMSNotification("555-1234", "Hi")
    assert n.get_preview() == "Hi"


def test_get_preview_exact_20_chars():
    n = SMSNotification("555-1234", "12345678901234567890")
    assert n.get_preview() == "12345678901234567890"


def test_get_preview_long_message_truncated():
    n = SMSNotification("555-1234", "This is a very long message indeed")
    assert n.get_preview() == "This is a very long ..."


def test_send_all_mixed_list():
    notifications = [
        EmailNotification("a@b.com", "Hi", "Hello"),
        SMSNotification("555-0000", "Short msg"),
        PushNotification("user1", "Alert!", "AppX"),
    ]
    results = send_all(notifications)
    assert results == [
        "Email to a@b.com: [Hello] Hi",
        "SMS to 555-0000: Short msg",
        "[AppX] Push to user1: Alert!",
    ]


def test_send_all_single_type():
    notifications = [
        SMSNotification("111", "Msg one"),
        SMSNotification("222", "Msg two"),
    ]
    results = send_all(notifications)
    assert results == ["SMS to 111: Msg one", "SMS to 222: Msg two"]


def test_base_notification_send_raises():
    n = Notification("someone", "something")
    with pytest.raises(NotImplementedError, match="Subclasses must implement send()"):
        n.send()


def test_email_str_format():
    n = EmailNotification("bob@example.com", "Hello", "Greeting")
    assert str(n) == "EmailNotification to bob@example.com (subject: Greeting)"


def test_sms_str_format():
    n = SMSNotification("555-1234", "Hello!")
    assert str(n) == "SMSNotification to 555-1234"


def test_push_str_format():
    n = PushNotification("alice", "Hey", "MyApp")
    assert str(n) == "PushNotification from MyApp to alice"


def test_duck_typing_custom_class_in_send_all():
    class SlackNotification:
        def send(self):
            return "Slack message sent"

    results = send_all([SlackNotification()])
    assert results == ["Slack message sent"]
