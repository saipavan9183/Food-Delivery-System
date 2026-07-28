from pydantic import BaseModel
from typing import Optional
from datetime import time


class RestaurantUpdate(BaseModel):
    restaurant_name: Optional[str] = None
    opening_time: Optional[time] = None
    closing_time: Optional[time] = None
    status: Optional[str] = None
