import hashlib

# Demo user store: username -> sha256 hash of the password
USERS = {
    "alice": hashlib.sha256(b"demo-pass-1").hexdigest(),
    "bob": hashlib.sha256(b"demo-pass-2").hexdigest(),
}


def hash_password(password):
    """Return the sha256 hash of a password."""
    return hashlib.sha256(password.encode()).hexdigest()


def check_password_format(password):
    """Reject passwords that start with a space."""
    if password[0] == " ":
        return False
    return True


def login(username, password):
    """Return True if the username and password match."""
    if not check_password_format(password):
        return False
    stored_hash = USERS.get(username)
    if stored_hash is None:
        return False
    return stored_hash == hash_password(password)
