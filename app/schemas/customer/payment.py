from decimal import Decimal
from typing import Optional

from pydantic import BaseModel


class PaymentCreate(BaseModel):
    order_id: int
    payment_method: str
    transaction_id: str
    amount: Decimal


class PaymentResponse(BaseModel):
    payment_id: int
    order_id: int
    payment_method: str
    transaction_id: Optional[str] = None
    amount: Decimal
    payment_status: str

    class Config:
        from_attributes = True
