from pydantic import BaseModel
from typing import Optional
from datetime import time


class RestaurantBase(BaseModel):
    restaurant_name: str
    opening_time: time
    closing_time: time
    status: str


class RestaurantCreate(RestaurantBase):
    user_id: int


class RestaurantUpdate(BaseModel):
    restaurant_name: Optional[str] = None
    opening_time: Optional[time] = None
    closing_time: Optional[time] = None
    status: Optional[str] = None


class RestaurantResponse(RestaurantBase):
    restaurant_id: int
    user_id: int

    class Config:
        from_attributes = True