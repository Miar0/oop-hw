import pytest
from src.task_01_encapsulation import UserProfile


def test_valid_construction():
    u = UserProfile("alice", "alice@example.com", "secret123")
    assert u.username == "alice"
    assert u.email == "alice@example.com"


def test_username_too_short_raises():
    with pytest.raises(ValueError, match="Username too short"):
        UserProfile("ab", "a@b.com", "secret123")


def test_password_too_short_raises():
    with pytest.raises(ValueError, match="Password too short"):
        UserProfile("alice", "a@b.com", "123")


def test_email_getter():
    u = UserProfile("alice", "alice@example.com", "secret123")
    assert u.email == "alice@example.com"


def test_email_setter_valid():
    u = UserProfile("alice", "alice@example.com", "secret123")
    u.email = "new@example.com"
    assert u.email == "new@example.com"


def test_email_setter_invalid_raises():
    u = UserProfile("alice", "alice@example.com", "secret123")
    with pytest.raises(ValueError, match="Invalid email"):
        u.email = "notanemail"


def test_login_count_starts_at_zero():
    u = UserProfile("alice", "alice@example.com", "secret123")
    assert u.login_count == 0


def test_login_count_no_setter():
    u = UserProfile("alice", "alice@example.com", "secret123")
    with pytest.raises(AttributeError):
        u.login_count = 5


def test_login_correct_password_returns_true():
    u = UserProfile("alice", "alice@example.com", "secret123")
    assert u.login("secret123") is True


def test_login_wrong_password_returns_false():
    u = UserProfile("alice", "alice@example.com", "secret123")
    assert u.login("wrongpass") is False


def test_login_increments_count_on_success():
    u = UserProfile("alice", "alice@example.com", "secret123")
    u.login("secret123")
    u.login("secret123")
    assert u.login_count == 2


def test_login_does_not_increment_on_failure():
    u = UserProfile("alice", "alice@example.com", "secret123")
    u.login("wrongpass")
    assert u.login_count == 0


def test_change_password_success():
    u = UserProfile("alice", "alice@example.com", "secret123")
    u.change_password("secret123", "newpass456")
    assert u.login("newpass456") is True


def test_change_password_wrong_old_raises():
    u = UserProfile("alice", "alice@example.com", "secret123")
    with pytest.raises(ValueError, match="Wrong password"):
        u.change_password("wrongold", "newpass456")


def test_change_password_new_too_short_raises():
    u = UserProfile("alice", "alice@example.com", "secret123")
    with pytest.raises(ValueError, match="Password too short"):
        u.change_password("secret123", "abc")


def test_str_format():
    u = UserProfile("alice", "alice@example.com", "secret123")
    assert str(u) == "UserProfile(username=alice, email=alice@example.com)"


def test_repr_format():
    u = UserProfile("alice", "alice@example.com", "secret123")
    u.login("secret123")
    u.login("secret123")
    u.login("secret123")
    assert repr(u) == "UserProfile(username='alice', email='alice@example.com', logins=3)"
