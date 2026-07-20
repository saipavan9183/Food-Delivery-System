from sqlalchemy.orm import Session

from app.models.payment import Payment
from app.schemas.customer.payment import PaymentCreate


def make_payment(db: Session, payload: PaymentCreate):

    payment = Payment(
        order_id=payload.order_id,
        payment_method=payload.payment_method,
        transaction_id=payload.transaction_id,
        amount=payload.amount,
        payment_status="Completed",
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment


def get_payments(db: Session):

    return db.query(Payment).all()


def get_payment_by_order(db: Session, order_id: int):

    return db.query(Payment).filter(
        Payment.order_id == order_id
    ).first()
