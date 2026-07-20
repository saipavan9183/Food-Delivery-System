from pydantic import BaseModel
from typing import Optional


class DeliveryAgentBase(BaseModel):
    address_id: int
    vehicle_number: str
    license_number: str
    status: str
    is_available: bool


class DeliveryAgentCreate(DeliveryAgentBase):
    user_id: int


class DeliveryAgentUpdate(BaseModel):
    address_id: Optional[int] = None
    vehicle_number: Optional[str] = None
    license_number: Optional[str] = None
    status: Optional[str] = None
    is_available: Optional[bool] = None


class DeliveryAgentResponse(DeliveryAgentBase):
    agent_id: int
    user_id: int

    class Config:
        from_attributes = True