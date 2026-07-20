from pydantic import BaseModel, EmailStr

from app.schemas.auth.user import CurrentUserResponse


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: CurrentUserResponse
