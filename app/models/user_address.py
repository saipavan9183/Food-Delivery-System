from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class UserAddress(Base):

    __tablename__ = "user_addresses"

    address_id = Column(
        Integer,
        primary_key=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False
    )

    address_type = Column(
        String(30)
    )

    contact_name = Column(
        String(100)
    )

    contact_phone = Column(
        String(15)
    )

    street = Column(
        String(150)
    )

    area = Column(
        String(100)
    )

    city = Column(
        String(50)
    )

    district = Column(
        String(50)
    )

    state = Column(
        String(50)
    )

    country = Column(
        String(50)
    )

    pincode = Column(
        String(10)
    )

    landmark = Column(
        String(100)
    )

    is_default = Column(
        Boolean,
        default=False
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
        back_populates="addresses"
    )
    delivery_agents = relationship(
    "DeliveryAgent",
    back_populates="address"
)
    orders = relationship(
    "Order",
    back_populates="address"
)