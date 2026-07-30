from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies.dependencies import get_current_user, get_db
from app.schemas.auth.register import (
    RegisterRequest,
    RestaurantAdminRegisterRequest,
    DeliveryAgentRegisterRequest,
    RegisterResponse,
    ForgotPasswordRequest,
    VerifyOtpRequest,
    ResetPasswordRequest,
)
from app.schemas.auth.token import LoginRequest, TokenResponse
from app.schemas.auth.user import CurrentUserResponse
from app.services import auth_service

router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


# Customer Registration
@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    payload: RegisterRequest,
    db: Session = Depends(get_db),
):
    return auth_service.register_user(db, payload)


# Restaurant Admin Registration
@router.post(
    "/register/restaurant-admin",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_restaurant_admin(
    payload: RestaurantAdminRegisterRequest,
    db: Session = Depends(get_db),
):
    return auth_service.register_restaurant_admin(db, payload)


# Delivery Agent Registration
@router.post(
    "/register/delivery-agent",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_delivery_agent(
    payload: DeliveryAgentRegisterRequest,
    db: Session = Depends(get_db),
):
    return auth_service.register_delivery_agent(db, payload)


# Login
@router.post("/login", response_model=TokenResponse)
def login(
    payload: LoginRequest,
    db: Session = Depends(get_db),
):
    token_payload = auth_service.login(db, payload)

    if not token_payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return token_payload


# Current User
@router.get("/me", response_model=CurrentUserResponse)
def get_me(
    current_user=Depends(get_current_user),
):
    return current_user

# Forgot Password
@router.post("/forgot-password")
def forgot_password(
    payload: ForgotPasswordRequest,
    db: Session = Depends(get_db),
):
    return auth_service.forgot_password(
        db,
        payload,
    )
@router.post("/verify-otp")
def verify_otp(
    payload: VerifyOtpRequest,
):
    return auth_service.verify_otp(payload)

# Reset Password
@router.post("/reset-password")
def reset_password(
    payload: ResetPasswordRequest,
    db: Session = Depends(get_db),
):
    return auth_service.reset_password(
        db,
        payload,
    )