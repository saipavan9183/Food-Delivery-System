from sqlalchemy import Column,Integer,Numeric,DateTime,ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class OrderItem(Base):

    __tablename__="order_items"

    order_item_id=Column(Integer,primary_key=True)

    order_id=Column(Integer,ForeignKey("orders.order_id"),nullable=False)

    item_id=Column(Integer,ForeignKey("menu_items.item_id"),nullable=False)

    quantity=Column(Integer)

    unit_price=Column(Numeric(10,2))

    total_price=Column(Numeric(10,2))

    created_by=Column(Integer)

    created_at=Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_by=Column(Integer)

    updated_at=Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    order=relationship(
        "Order",
        back_populates="order_items"
    )

    menu_item=relationship(
        "MenuItem",
        back_populates="order_items"
    )