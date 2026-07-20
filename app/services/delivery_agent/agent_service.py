from sqlalchemy.orm import Session

from app.models.delivery_agent import DeliveryAgent
from app.models.order import Order


def set_availability(db: Session, agent_id: int, is_available: bool):

    agent = db.query(DeliveryAgent).filter(
        DeliveryAgent.agent_id == agent_id
    ).first()

    if not agent:
        return None

    agent.is_available = is_available

    db.commit()
    db.refresh(agent)

    return agent


def get_orders_for_agent(db: Session, agent_id: int):

    return db.query(Order).filter(Order.agent_id == agent_id).all()


def assign_order(db: Session, order_id: int, agent_id: int):

    order = db.query(Order).filter(Order.order_id == order_id).first()

    if not order:
        return None

    order.agent_id = agent_id

    db.commit()
    db.refresh(order)

    return order
