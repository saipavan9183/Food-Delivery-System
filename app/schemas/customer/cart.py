from typing import List

from pydantic import BaseModel


class CartItemAdd(BaseModel):
    user_id: int
    restaurant_id: int
    item_id: int
    quantity: int = 1


class CartItemUpdate(BaseModel):
    quantity: int


class CartItemResponse(BaseModel):
    cart_item_id: int
    cart_id: int
    item_id: int
    quantity: int

    class Config:
        from_attributes = True


class CartResponse(BaseModel):
    cart_id: int
    user_id: int
    restaurant_id: int
    cart_items: List[CartItemResponse] = []

    class Config:
        from_attributes = True
