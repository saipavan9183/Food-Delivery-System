from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies.dependencies import get_current_user, get_db
from app.schemas.auth.register import (
    ChangePasswordRequest,
    RegisterRequest,
    RegisterResponse,
    RestaurantAdminRegisterRequest,
)
from app.schemas.auth.token import LoginRequest, TokenResponse
from app.schemas.auth.user import CurrentUserResponse
from app.services import auth_service


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):

    return auth_service.register_user(db, payload)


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


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):

    token_payload = auth_service.login(db, payload)

    if not token_payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return token_payload


@router.get("/me", response_model=CurrentUserResponse)
def get_me(current_user=Depends(get_current_user)):

    return current_user


@router.patch("/change-password")
def change_password(
    payload: ChangePasswordRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):

    return auth_service.change_password(db, current_user, payload)
