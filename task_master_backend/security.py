from datetime import datetime, timedelta, timezone
from typing import Any, Optional
from jose import jwt
from settings import settings

def create_token(subject: str | int, expires_delta: timedelta, token_type: str) -> str:
    now = datetime.now(timezone.utc)
    exp = now + expires_delta
    to_encode = {
        "sub": str(subject),
        "type": token_type,
        "iat": int(now.timestamp()),
        "exp": int(exp.timestamp()),
    }
    return jwt.encode(to_encode, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)

def create_access_token(subject: str | int) -> str:
    return create_token(
        subject,
        timedelta(minutes=settings.access_token_expires_minutes),
        token_type="access",
    )

def create_refresh_token(subject: str | int) -> str:
    return create_token(
        subject,
        timedelta(days=settings.refresh_token_expires_days),
        token_type="refresh",
    )

def decode_token(token: str) -> dict[str, Any]:
    return jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
