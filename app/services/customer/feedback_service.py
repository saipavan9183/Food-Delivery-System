from sqlalchemy.orm import Session

from app.models.feedback import Feedback
from app.models.order import Order
from app.schemas.customer.feedback import FeedbackCreate, FeedbackUpdate


def create_feedback(db: Session, payload: FeedbackCreate):

    feedback = Feedback(
        order_id=payload.order_id,
        rating=payload.rating,
        comments=payload.comments,
    )

    db.add(feedback)
    db.commit()
    db.refresh(feedback)

    return feedback


def get_all_feedback(db: Session):

    return db.query(Feedback).all()


def get_feedback_by_restaurant(db: Session, restaurant_id: int):

    return (
        db.query(Feedback)
        .join(Order, Feedback.order_id == Order.order_id)
        .filter(Order.restaurant_id == restaurant_id)
        .all()
    )


def get_feedback(db: Session, feedback_id: int):

    return db.query(Feedback).filter(
        Feedback.feedback_id == feedback_id
    ).first()


def update_feedback(
    db: Session,
    feedback_id: int,
    payload: FeedbackUpdate,
):

    feedback = get_feedback(db, feedback_id)

    if not feedback:
        return None

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(feedback, key, value)

    db.commit()
    db.refresh(feedback)

    return feedback


def delete_feedback(db: Session, feedback_id: int):

    feedback = get_feedback(db, feedback_id)

    if not feedback:
        return None

    db.delete(feedback)
    db.commit()

    return feedback
