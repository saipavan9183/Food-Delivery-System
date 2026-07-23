from pydantic import BaseModel, EmailStr
from typing import Optional


class RestaurantAdminCreate(BaseModel):
    first_name: str
    last_name: Optional[str] = None
    email: EmailStr
    password: str
    phone: str


class RestaurantAdminUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None


class RestaurantAdminResponse(BaseModel):
    user_id: int
    first_name: str
    last_name: Optional[str]
    email: EmailStr
    phone: str

    class Config:
        from_attributes = True