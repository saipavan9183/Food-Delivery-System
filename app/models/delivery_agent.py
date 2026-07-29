from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class DeliveryAgent(Base):

    __tablename__ = "delivery_agents"

    agent_id = Column(
        Integer,
        primary_key=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False,
        unique=True
    )

    address_id = Column(
        Integer,
        ForeignKey("user_addresses.address_id"),
        nullable=True
    )

    vehicle_number = Column(
        String(20)
    )

    license_number = Column(
        String(50)
    )

    status = Column(
        String(20),
        default="Pending"
    )

    is_available = Column(
        Boolean,
        default=True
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
        back_populates="delivery_agent"
    )

    address = relationship(
        "UserAddress",
        back_populates="delivery_agents"
    )