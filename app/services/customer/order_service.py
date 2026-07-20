from sqlalchemy.orm import Session

from app.models.order import Order
from app.schemas.customer.order import OrderCreate


def place_order(db: Session, payload: OrderCreate):

    order = Order(
        user_id=payload.user_id,
        restaurant_id=payload.restaurant_id,
        address_id=payload.address_id,
        subtotal=payload.subtotal,
        tax=payload.tax,
        delivery_fee=payload.delivery_fee,
        total_amount=payload.total_amount,
        order_status="Pending",
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    return order


def get_orders(db: Session, user_id: int):

    return db.query(Order).filter(Order.user_id == user_id).all()


def get_order(db: Session, order_id: int):

    return db.query(Order).filter(Order.order_id == order_id).first()


def cancel_order(db: Session, order_id: int):

    order = get_order(db, order_id)

    if not order:
        return None

    order.order_status = "Cancelled"

    db.commit()
    db.refresh(order)

    return order
