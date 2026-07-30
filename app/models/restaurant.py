from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Time
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Restaurant(Base):

    __tablename__ = "restaurants"

    restaurant_id = Column(
        Integer,
        primary_key=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False
    )

    restaurant_name = Column(
        String(100),
        nullable=False
    )

    restaurant_address = Column(
        String(255),
        nullable=False
    )

    fssai_number = Column(
        String(50),
        unique=True,
        nullable=False
    )

    opening_time = Column(Time)

    closing_time = Column(Time)

    status = Column(
        String(20),
        default="Pending"
    )

    created_by = Column(Integer)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_by = Column(Integer)

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    user = relationship(
        "User",
        back_populates="restaurants"
    )

    orders = relationship(
        "Order",
        back_populates="restaurant"
    )

    menu_items = relationship(
        "MenuItem",
        back_populates="restaurant",
        cascade="all, delete-orphan"
    )

    carts = relationship(
        "Cart",
        back_populates="restaurant"
    )