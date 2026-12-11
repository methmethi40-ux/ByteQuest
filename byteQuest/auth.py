"""Authentication helpers for ByteQuest."""

import os
import secrets
import hashlib
from datetime import datetime, timedelta, timezone
from typing import Optional

from dotenv import load_dotenv
load_dotenv()

try:
    import bcrypt
except ImportError:  # pragma: no cover - fallback if bcrypt unavailable
    bcrypt = None

from byteQuest.models import User, UserSession


def hash_password(password: str) -> str:
    if bcrypt is not None:
        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    # Fallback: PBKDF2
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 200_000)
    return f"pbkdf2_sha256$200000${salt}${dk.hex()}"


def verify_password(password: str, password_hash: str) -> bool:
    if bcrypt is not None and password_hash.startswith("$2b$"):
        return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))
    if password_hash.startswith("pbkdf2_sha256$"):
        parts = password_hash.split("$")
        iterations = int(parts[2])
        salt = parts[3]
        dk = parts[4]
        computed = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), iterations)
        return computed.hex() == dk
    return False


def generate_token() -> str:
    return secrets.token_urlsafe(32)


def create_session(user: User, session) -> UserSession:
    token = generate_token()
    expires_at = datetime.now(timezone.utc) + timedelta(days=30)
    db_session = UserSession(user_id=user.id, token=token, expires_at=expires_at)
    session.add(db_session)
    session.commit()
    session.refresh(db_session)
    return db_session


def get_user_by_token(session, token: str) -> Optional[User]:
    if not token:
        return None
    db_session = session.exec(
        __import__("sqlmodel").select(UserSession).where(UserSession.token == token)
    ).first()
    if db_session is None:
        return None
    if db_session.expires_at < datetime.now(timezone.utc):
        session.delete(db_session)
        session.commit()
        return None
    return session.get(User, db_session.user_id)


def google_auth_url() -> str:
    client_id = os.getenv("GOOGLE_CLIENT_ID", "")
    if not client_id:
        return ""
    redirect_uri = os.getenv("GOOGLE_REDIRECT_URI", "http://localhost:3000/auth/google/callback")
    scope = "openid email profile"
    return (
        "https://accounts.google.com/o/oauth2/v2/auth"
        f"?client_id={client_id}"
        f"&redirect_uri={redirect_uri}"
        f"&response_type=code"
        f"&scope={scope}"
        f"&access_type=offline"
        f"&prompt=consent"
    )
