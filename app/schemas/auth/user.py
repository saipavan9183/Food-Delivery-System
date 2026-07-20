from typing import Optional

from pydantic import BaseModel, EmailStr


class RoleResponse(BaseModel):
    role_id: int
    role_name: str

    class Config:
        from_attributes = True


class CurrentUserResponse(BaseModel):
    user_id: int
    first_name: str
    last_name: Optional[str] = None
    email: EmailStr
    phone: Optional[str] = None
    role: RoleResponse

    class Config:
        from_attributes = True
