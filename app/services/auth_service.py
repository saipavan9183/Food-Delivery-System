from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from app.core.constants import (
    ROLE_CUSTOMER,
    ROLE_RESTAURANT_ADMIN,
    ROLE_DELIVERY_AGENT,
)
from app.core.security import (
    create_access_token,
    get_password_hash,
    verify_password,
)
from app.models.restaurant import Restaurant
from app.models.delivery_agent import DeliveryAgent
from app.models.role import Role
from app.models.user import User
from app.schemas.auth.register import (
    RegisterRequest,
    RestaurantAdminRegisterRequest,
    DeliveryAgentRegisterRequest,
    ForgotPasswordRequest,
    VerifyOtpRequest,
    ResetPasswordRequest,
)
from app.schemas.auth.token import LoginRequest

import random

otp_store = {}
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

    if get_user_by_email(db, payload.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )

    restaurant_admin_role = get_role_by_name(
        db,
        ROLE_RESTAURANT_ADMIN
    )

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
    db.flush()

    restaurant = Restaurant(
        user_id=user.user_id,
        restaurant_name=payload.restaurant_name,
        restaurant_address=payload.restaurant_address,
        fssai_number=payload.fssai_number,
        status="Pending",
    )

    db.add(restaurant)

    db.commit()
    db.refresh(user)

    return {
        "user_id": user.user_id,
        "email": user.email,
        "message": "Restaurant Admin registration successful",
    }

def register_delivery_agent(
    db: Session,
    payload: DeliveryAgentRegisterRequest,
):

    if get_user_by_email(db, payload.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )

    delivery_agent_role = get_role_by_name(
        db,
        ROLE_DELIVERY_AGENT
    )

    if delivery_agent_role is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Delivery Agent role is not configured",
        )

    user = User(
        first_name=payload.first_name,
        last_name=payload.last_name,
        email=payload.email,
        password_hash=get_password_hash(payload.password),
        phone=payload.phone,
        role_id=delivery_agent_role.role_id,
    )

    db.add(user)
    db.flush()

    delivery_agent = DeliveryAgent(
        user_id=user.user_id,
        vehicle_number=payload.vehicle_number,
        license_number=payload.license_number,
        status="Pending",
    )

    db.add(delivery_agent)

    db.commit()
    db.refresh(user)

    return {
        "user_id": user.user_id,
        "email": user.email,
        "message": "Delivery Agent registration successful",
    }

def forgot_password(db: Session, payload: ForgotPasswordRequest):

    user = get_user_by_email(db, payload.email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    otp = str(random.randint(100000, 999999))

    otp_store[payload.email] = {
        "otp": otp,
        "verified": False,
    }

    return {
        "message": "OTP generated successfully",
        "otp": otp,  # For testing only
    }
def verify_otp(payload: VerifyOtpRequest):

    data = otp_store.get(payload.email)

    if not data:
        raise HTTPException(
            status_code=400,
            detail="OTP not found",
        )

    if data["otp"] != payload.otp:
        raise HTTPException(
            status_code=400,
            detail="Invalid OTP",
        )

    data["verified"] = True

    return {
        "message": "OTP verified successfully",
    }    
def reset_password(
    db: Session,
    payload: ResetPasswordRequest,
):

    data = otp_store.get(payload.email)

    if not data or not data["verified"]:
        raise HTTPException(
            status_code=400,
            detail="OTP not verified",
        )

    user = get_user_by_email(db, payload.email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found",
        )

    user.password_hash = get_password_hash(
        payload.new_password
    )

    db.commit()

    del otp_store[payload.email]

    return {
        "message": "Password reset successful",
    }