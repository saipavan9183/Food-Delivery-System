from datetime import datetime, timedelta, timezone
from typing import Any

from jose import jwt
from passlib.context import CryptContext

from app.core.config import ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def _get_jwt_settings() -> tuple[str, str]:

	if not SECRET_KEY:
		raise RuntimeError("SECRET_KEY is not configured.")

	if not ALGORITHM:
		raise RuntimeError("ALGORITHM is not configured.")

	return SECRET_KEY, ALGORITHM


def verify_password(plain_password: str, password_hash: str) -> bool:

	return pwd_context.verify(plain_password, password_hash)


def get_password_hash(password: str) -> str:

	return pwd_context.hash(password)


def create_access_token(
	data: dict[str, Any],
	expires_delta: timedelta | None = None
) -> str:

	secret_key, algorithm = _get_jwt_settings()

	token_data = data.copy()
	expires_at = datetime.now(timezone.utc) + (
		expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
	)
	token_data.update({"exp": expires_at})

	return jwt.encode(token_data, secret_key, algorithm=algorithm)


def decode_access_token(token: str) -> dict[str, Any]:

	secret_key, algorithm = _get_jwt_settings()

	return jwt.decode(token, secret_key, algorithms=[algorithm])
