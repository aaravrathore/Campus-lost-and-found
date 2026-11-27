"""Module 01 - Login (Sahil).
Passwords are stored as SHA-256 hashes, never as plain text."""
import hashlib


def _hash(password):
    return hashlib.sha256(password.encode()).hexdigest()


USERS = {
    "admin": _hash("admin123"),
    "student": _hash("student123"),
}


def check_login(username, password):
    """True if username/password are valid."""
    username = (username or "").strip().lower()
    return username in USERS and USERS[username] == _hash(password or "")
