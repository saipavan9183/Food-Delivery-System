from typing import Optional

from sqlalchemy.orm import Session

from app.models.order import Order


def get_orders(
    db: Session,
    restaurant_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100
):

    query = db.query(Order)

    if restaurant_id is not None:
        query = query.filter(Order.restaurant_id == restaurant_id)

    return query.offset(skip).limit(limit).all()


def get_order(db: Session, order_id: int):

    return db.query(Order).filter(
        Order.order_id == order_id
    ).first()


def update_order_status(
    db: Session,
    order_id: int,
    status: str
):

    order = get_order(db, order_id)

    if not order:
        return None

    order.order_status = status

    db.commit()

    db.refresh(order)

    return order