from pydantic import BaseModel
from typing import Optional


class OrderStatusUpdate(BaseModel):
    order_status: str


class OrderResponse(BaseModel):
    order_id: int
    user_id: int
    restaurant_id: int
    order_status: str
    subtotal: float
    tax: float
    delivery_fee: float
    total_amount: float

    class Config:
        from_attributes = True