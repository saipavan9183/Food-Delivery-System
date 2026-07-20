from typing import Optional

from pydantic import BaseModel


class AddressBase(BaseModel):
    address_type: Optional[str] = None
    contact_name: Optional[str] = None
    contact_phone: Optional[str] = None
    street: Optional[str] = None
    area: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    pincode: Optional[str] = None
    landmark: Optional[str] = None
    is_default: bool = False


class AddressCreate(AddressBase):
    user_id: int


class AddressUpdate(BaseModel):
    address_type: Optional[str] = None
    contact_name: Optional[str] = None
    contact_phone: Optional[str] = None
    street: Optional[str] = None
    area: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    pincode: Optional[str] = None
    landmark: Optional[str] = None
    is_default: Optional[bool] = None


class AddressResponse(AddressBase):
    address_id: int
    user_id: int

    class Config:
        from_attributes = True
