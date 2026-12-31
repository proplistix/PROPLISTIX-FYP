"""Authentication: bcrypt password hashing + JWT (US-01/US-02, NFR-S1)."""

import os
import re
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

JWT_SECRET = os.environ.get("PROPLISTIX_JWT_SECRET", "prototype-dev-secret-change-me")
JWT_ALGORITHM = "HS256"
JWT_EXPIRY_MINUTES = 60

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validate_registration(full_name, email, password, confirm_password=None):
    """Return {field: error} per SRS acceptance criteria for US-01."""
    errors = {}
    if not full_name or not str(full_name).strip():
        errors["full_name"] = "Full Name is required"
    elif not (3 <= len(str(full_name).strip()) <= 50):
        errors["full_name"] = "Full Name must be 3–50 characters"

    if not email or not str(email).strip():
        errors["email"] = "Email is required"
    elif not EMAIL_RE.match(str(email).strip()):
        errors["email"] = "Enter a valid email address"

    if not password:
        errors["password"] = "Password is required"
    elif not (8 <= len(password) <= 20):
        errors["password"] = "Password must be 8–20 characters"
    elif not (
        re.search(r"[A-Z]", password)
        and re.search(r"[a-z]", password)
        and re.search(r"\d", password)
        and re.search(r"[^A-Za-z0-9]", password)
    ):
        errors["password"] = (
            "Password must contain an uppercase letter, a lowercase letter, "
            "a digit and a special character"
        )

    if confirm_password is not None and confirm_password != password:
        errors["confirm_password"] = "Passwords do not match"
    return errors


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode(), password_hash.encode())
    except (ValueError, TypeError):
        return False


def create_access_token(user_id, email, role):
    payload = {
        "sub": str(user_id),
        "email": email,
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=JWT_EXPIRY_MINUTES),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def decode_access_token(token):
    return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
