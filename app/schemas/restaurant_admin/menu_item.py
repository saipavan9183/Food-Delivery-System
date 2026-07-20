from pydantic import BaseModel
from typing import Optional


class MenuItemBase(BaseModel):
    item_name: str
    category: str
    description: Optional[str] = None
    price: float
    is_veg: bool
    is_available: bool
    stock_items: int


class MenuItemCreate(MenuItemBase):
    restaurant_id: int


class MenuItemUpdate(BaseModel):
    item_name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    is_veg: Optional[bool] = None
    is_available: Optional[bool] = None
    stock_items: Optional[int] = None


class MenuItemResponse(MenuItemBase):
    item_id: int
    restaurant_id: int

    class Config:
        from_attributes = True