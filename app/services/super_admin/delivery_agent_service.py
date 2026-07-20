from sqlalchemy.orm import Session

from app.models.delivery_agent import DeliveryAgent
from app.schemas.super_admin.delivery_agent import (
    DeliveryAgentCreate,
    DeliveryAgentUpdate
)


def create_agent(db: Session, agent: DeliveryAgentCreate):

    db_agent = DeliveryAgent(**agent.model_dump())

    db.add(db_agent)
    db.commit()
    db.refresh(db_agent)

    return db_agent


def get_agents(db: Session):

    return db.query(DeliveryAgent).all()


def get_agent(db: Session, agent_id: int):

    return db.query(DeliveryAgent).filter(
        DeliveryAgent.agent_id == agent_id
    ).first()


def update_agent(
    db: Session,
    agent_id: int,
    agent: DeliveryAgentUpdate
):

    db_agent = get_agent(db, agent_id)

    if not db_agent:
        return None

    update_data = agent.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_agent, key, value)

    db.commit()

    db.refresh(db_agent)

    return db_agent


def delete_agent(db: Session, agent_id: int):

    db_agent = get_agent(db, agent_id)

    if not db_agent:
        return None

    db.delete(db_agent)

    db.commit()

    return db_agent