from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class CartItem(Base):

    __tablename__ = "cart_items"

    cart_item_id = Column(
        Integer,
        primary_key=True
    )

    cart_id = Column(
        Integer,
        ForeignKey("cart.cart_id"),
        nullable=False
    )

    item_id = Column(
        Integer,
        ForeignKey("menu_items.item_id"),
        nullable=False
    )

    quantity = Column(
        Integer,
        default=1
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

    cart = relationship(
        "Cart",
        back_populates="cart_items"
    )

    menu_item = relationship(
        "MenuItem",
        back_populates="cart_items"
    )