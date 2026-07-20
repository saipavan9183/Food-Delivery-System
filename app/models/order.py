from sqlalchemy import Column,Integer,String,Numeric,DateTime,ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Order(Base):

    __tablename__="orders"

    order_id=Column(Integer,primary_key=True)

    user_id=Column(Integer,ForeignKey("users.user_id"),nullable=False)

    restaurant_id=Column(Integer,ForeignKey("restaurants.restaurant_id"),nullable=False)

    address_id=Column(Integer,ForeignKey("user_addresses.address_id"),nullable=False)

    agent_id=Column(Integer,ForeignKey("delivery_agents.agent_id"))

    order_status=Column(String(30),default="Pending")

    subtotal=Column(Numeric(10,2))

    tax=Column(Numeric(10,2))

    delivery_fee=Column(Numeric(10,2))

    total_amount=Column(Numeric(10,2))

    order_date=Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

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

    user=relationship(
        "User",
        back_populates="orders"
    )

    restaurant=relationship(
        "Restaurant",
        back_populates="orders"
    )

    order_items=relationship(
        "OrderItem",
        back_populates="order",
        cascade="all, delete-orphan"
    )

    payment=relationship(
        "Payment",
        back_populates="order",
        uselist=False
    )

    feedback=relationship(
        "Feedback",
        back_populates="order",
        uselist=False
    )
    address = relationship(
    "UserAddress",
    back_populates="orders"
)