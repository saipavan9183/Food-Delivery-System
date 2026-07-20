from typing import Optional

from pydantic import BaseModel


class FeedbackCreate(BaseModel):
    order_id: int
    rating: int
    comments: Optional[str] = None


class FeedbackUpdate(BaseModel):
    rating: Optional[int] = None
    comments: Optional[str] = None


class FeedbackResponse(BaseModel):
    feedback_id: int
    order_id: int
    rating: int
    comments: Optional[str] = None

    class Config:
        from_attributes = True
