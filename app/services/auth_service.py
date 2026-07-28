from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from app.core.constants import ROLE_CUSTOMER, ROLE_RESTAURANT_ADMIN
from app.core.security import (
    create_access_token,
    get_password_hash,
    verify_password,
)
from app.models.role import Role
from app.models.user import User
from app.schemas.auth.register import (
    ChangePasswordRequest,
    RegisterRequest,
    RestaurantAdminRegisterRequest,
)
from app.schemas.auth.token import LoginRequest


def get_user_by_email(db: Session, email: str):

    return db.query(User).options(
        joinedload(User.role)
    ).filter(
        User.email == email
    ).first()


def get_user_by_id(db: Session, user_id: int):

    return db.query(User).options(
        joinedload(User.role)
    ).filter(
        User.user_id == user_id
    ).first()


def get_role_by_name(db: Session, role_name: str):

    normalized_role_name = (role_name or "").strip().upper()

    return db.query(Role).filter(
        func.upper(Role.role_name) == normalized_role_name
    ).first()


def authenticate_user(db: Session, email: str, password: str):

    user = get_user_by_email(db, email)

    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user


def build_login_payload(user: User):

    role_name = user.role.role_name if user.role else None

    access_token = create_access_token(
        {
            "sub": str(user.user_id),
            "email": user.email,
            "role": role_name,
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": user,
    }


def login(db: Session, payload: LoginRequest):

    user = authenticate_user(db, payload.email, payload.password)

    if not user:
        return None

    return build_login_payload(user)


def register_user(db: Session, payload: RegisterRequest):

    if get_user_by_email(db, payload.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )

    customer_role = get_role_by_name(db, ROLE_CUSTOMER)

    if customer_role is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Customer role is not configured",
        )

    user = User(
        first_name=payload.first_name,
        last_name=payload.last_name,
        email=payload.email,
        password_hash=get_password_hash(payload.password),
        phone=payload.phone,
        role_id=customer_role.role_id,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "user_id": user.user_id,
        "email": user.email,
        "message": "Registration successful",
    }


def register_restaurant_admin(
    db: Session,
    payload: RestaurantAdminRegisterRequest,
):
    """Register a restaurant owner as a Restaurant Admin without authentication."""

    if get_user_by_email(db, payload.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )

    restaurant_admin_role = get_role_by_name(db, ROLE_RESTAURANT_ADMIN)

    if restaurant_admin_role is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Restaurant Admin role is not configured",
        )

    user = User(
        first_name=payload.first_name,
        last_name=payload.last_name,
        email=payload.email,
        password_hash=get_password_hash(payload.password),
        phone=payload.phone,
        role_id=restaurant_admin_role.role_id,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "user_id": user.user_id,
        "email": user.email,
        "message": "Restaurant Admin registration successful",
    }


def change_password(
    db: Session,
    current_user: User,
    payload: ChangePasswordRequest,
):

    if not verify_password(
        payload.current_password,
        current_user.password_hash,
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect",
        )

    current_user.password_hash = get_password_hash(payload.new_password)

    db.commit()
    db.refresh(current_user)

    return {"message": "Password changed successfully"}
