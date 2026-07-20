from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Numeric,
    Boolean,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class MenuItem(Base):

    __tablename__ = "menu_items"

    item_id = Column(
        Integer,
        primary_key=True
    )

    restaurant_id = Column(
        Integer,
        ForeignKey("restaurants.restaurant_id"),
        nullable=False
    )

    item_name = Column(
        String(100),
        nullable=False
    )

    category = Column(
        String(50)
    )

    description = Column(
        Text
    )

    price = Column(
        Numeric(10, 2),
        nullable=False
    )

    is_veg = Column(
        Boolean,
        default=True
    )

    is_available = Column(
        Boolean,
        default=True
    )

    stock_items = Column(
        Integer,
        default=0
    )

    sold_items = Column(
        Integer,
        default=0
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

    restaurant = relationship(
        "Restaurant",
        back_populates="menu_items"
    )

    cart_items = relationship(
        "CartItem",
        back_populates="menu_item"
    )

    order_items = relationship(
        "OrderItem",
        back_populates="menu_item"
    )