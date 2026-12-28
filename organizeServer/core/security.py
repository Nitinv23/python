import jwt

from datetime import datetime, timedelta, timezone

from pwdlib import PasswordHash

from core.config import settings


password_hash = PasswordHash.recommended()


# 1. Hash password
def hash_password(password: str) -> str:

    return password_hash.hash(password)


# 2. Verify password
def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:

    return password_hash.verify(
        plain_password,
        hashed_password
    )


# 3. Create JWT access token
def create_access_token(data: dict) -> str:

    payload = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minute
    )

    payload.update({
        "exp": expire
    })

    token = jwt.encode(
        payload,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm
    )

    return token


# 4. Decode and verify JWT
def decode_access_token(token: str) -> dict:

    payload = jwt.decode(
        token,
        settings.jwt_secret_key,
        algorithms=[settings.jwt_algorithm]
    )

    return payload