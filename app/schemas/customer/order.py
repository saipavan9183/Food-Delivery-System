from decimal import Decimal

from pydantic import BaseModel


class OrderCreate(BaseModel):
    user_id: int
    restaurant_id: int
    address_id: int
    subtotal: Decimal
    tax: Decimal
    delivery_fee: Decimal
    total_amount: Decimal
