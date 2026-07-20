from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.constants import ROLE_DELIVERY_AGENT
from app.dependencies.dependencies import get_db, require_roles

from app.schemas.super_admin.delivery_agent import DeliveryAgentResponse
from app.schemas.delivery_agent.agent import AvailabilityUpdate
from app.schemas.restaurant_admin.order import OrderResponse, OrderStatusUpdate

from app.services.super_admin import delivery_agent_service
from app.services.restaurant_admin import order_service
from app.services.delivery_agent import agent_service

router = APIRouter(
    prefix="/delivery-agent",
    tags=["Delivery Agent"],
    dependencies=[Depends(require_roles(ROLE_DELIVERY_AGENT))],
)


@router.get("/agents/{agent_id}", response_model=DeliveryAgentResponse)
def get_agent(agent_id: int, db: Session = Depends(get_db)):
    agent = delivery_agent_service.get_agent(db, agent_id)

    if not agent:
        raise HTTPException(404, "Delivery Agent not found")

    return agent


@router.patch(
    "/agents/{agent_id}/availability",
    response_model=DeliveryAgentResponse,
)
def update_availability(
    agent_id: int,
    payload: AvailabilityUpdate,
    db: Session = Depends(get_db),
):
    agent = agent_service.set_availability(db, agent_id, payload.is_available)

    if not agent:
        raise HTTPException(404, "Delivery Agent not found")

    return agent


@router.get("/agents/{agent_id}/orders", response_model=list[OrderResponse])
def get_assigned_orders(agent_id: int, db: Session = Depends(get_db)):
    return agent_service.get_orders_for_agent(db, agent_id)


@router.patch(
    "/orders/{order_id}/assign/{agent_id}",
    response_model=OrderResponse,
)
def assign_order(order_id: int, agent_id: int, db: Session = Depends(get_db)):
    order = agent_service.assign_order(db, order_id, agent_id)

    if not order:
        raise HTTPException(404, "Order not found")

    return order


@router.patch("/orders/{order_id}/status", response_model=OrderResponse)
def update_order_status(
    order_id: int,
    payload: OrderStatusUpdate,
    db: Session = Depends(get_db),
):
    order = order_service.update_order_status(
        db,
        order_id,
        payload.order_status,
    )

    if not order:
        raise HTTPException(404, "Order not found")

    return order
