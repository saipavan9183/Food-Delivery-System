from datetime import time

from pydantic import BaseModel


class RestaurantCreate(BaseModel):
    restaurant_name: str
    opening_time: time
    closing_time: time


class RestaurantResponse(BaseModel):
    restaurant_id: int
    user_id: int
    restaurant_name: str
    opening_time: time
    closing_time: time
    status: str

    class Config:
        from_attributes = True
