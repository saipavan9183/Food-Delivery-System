from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Payment(Base):

    __tablename__ = "payments"

    payment_id = Column(
        Integer,
        primary_key=True
    )

    order_id = Column(
        Integer,
        ForeignKey("orders.order_id"),
        nullable=False,
        unique=True
    )

    payment_method = Column(
        String(30),
        nullable=False
    )

    transaction_id = Column(
        String(100),
        unique=True
    )

    amount = Column(
        Numeric(10, 2),
        nullable=False
    )

    payment_status = Column(
        String(20),
        default="Pending"
    )

    payment_date = Column(
        DateTime(timezone=True),
        server_default=func.now()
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

    order = relationship(
        "Order",
        back_populates="payment"
    )