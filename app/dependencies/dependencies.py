from typing import Callable

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.core.security import decode_access_token
from app.models.user import User
from app.services.auth_service import get_user_by_id


bearer_scheme = HTTPBearer(auto_error=False)


def get_db():

    db: Session = SessionLocal()

    try:
        yield db

    finally:
        db.close()


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: Session = Depends(get_db)
) -> User:

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if not credentials or not credentials.credentials:
        raise credentials_exception

    try:
        payload = decode_access_token(credentials.credentials)
        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        user_id = int(user_id)
    except (JWTError, TypeError, ValueError):
        raise credentials_exception

    user = get_user_by_id(db, user_id)

    if not user:
        raise credentials_exception

    return user


def require_roles(*allowed_roles: str) -> Callable:

    normalized_allowed_roles = {
        role.strip().upper() for role in allowed_roles
    }

    def role_dependency(current_user: User = Depends(get_current_user)) -> User:

        role_name = current_user.role.role_name if current_user.role else None
        normalized_role_name = (role_name or "").strip().upper()

        if normalized_role_name not in normalized_allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have access to this resource"
            )

        return current_user

    return role_dependency