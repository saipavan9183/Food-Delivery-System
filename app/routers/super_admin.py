from fastapi import APIRouter, Depends, HTTPException , status
from sqlalchemy.orm import Session

from app.dependencies.dependencies import get_db, require_roles

from app.schemas.super_admin.restaurant import (
    RestaurantCreate,
    RestaurantUpdate,
    RestaurantResponse
)

from app.schemas.super_admin.delivery_agent import (
    DeliveryAgentCreate,
    DeliveryAgentUpdate,
    DeliveryAgentResponse
)

from app.services.super_admin import (
    restaurant_service,
    delivery_agent_service,
    user_service
)

from app.schemas.super_admin.user import (
    RestaurantAdminCreate,
    RestaurantAdminUpdate,
    RestaurantAdminResponse,
)

router = APIRouter(
    prefix="/super-admin",
    tags=["Super Admin"],  
    dependencies=[Depends(require_roles("SUPER_ADMIN"))])


@router.post(
    "/restaurant-admins",
    response_model=RestaurantAdminResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_restaurant_admin_user(
    payload: RestaurantAdminCreate,
    db: Session = Depends(get_db),
):
    return user_service.create_restaurant_admin(
        db,
        payload,
    )
# ---------------- RESTAURANTS ---------------- #

@router.post("/restaurants", response_model=RestaurantResponse)
def create_restaurant(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db)
):
    return restaurant_service.create_restaurant(db, restaurant)


@router.get("/restaurants", response_model=list[RestaurantResponse])
def get_restaurants(
    db: Session = Depends(get_db)
):
    return restaurant_service.get_restaurants(db)


@router.get("/restaurants/{restaurant_id}", response_model=RestaurantResponse)
def get_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    restaurant = restaurant_service.get_restaurant_by_id(
        db,
        restaurant_id
    )

    if not restaurant:
        raise HTTPException(404, "Restaurant not found")

    return restaurant


@router.put("/restaurants/{restaurant_id}", response_model=RestaurantResponse)
def update_restaurant(
    restaurant_id: int,
    restaurant: RestaurantUpdate,
    db: Session = Depends(get_db)
):
    updated = restaurant_service.update_restaurant(
        db,
        restaurant_id,
        restaurant
    )

    if not updated:
        raise HTTPException(404, "Restaurant not found")

    return updated


@router.delete("/restaurants/{restaurant_id}")
def delete_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    deleted = restaurant_service.delete_restaurant(
        db,
        restaurant_id
    )

    if not deleted:
        raise HTTPException(404, "Restaurant not found")

    return {"message": "Restaurant deleted successfully"}


@router.patch("/restaurants/{restaurant_id}/approve", response_model=RestaurantResponse)
def approve_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    restaurant = restaurant_service.approve_restaurant(
        db,
        restaurant_id
    )

    if not restaurant:
        raise HTTPException(404, "Restaurant not found")

    return restaurant


@router.patch("/restaurants/{restaurant_id}/reject", response_model=RestaurantResponse)
def reject_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    restaurant = restaurant_service.reject_restaurant(
        db,
        restaurant_id
    )

    if not restaurant:
        raise HTTPException(404, "Restaurant not found")

    return restaurant

# ---------------- DELIVERY AGENTS ---------------- #

@router.post("/delivery-agents", response_model=DeliveryAgentResponse)
def create_agent(
    agent: DeliveryAgentCreate,
    db: Session = Depends(get_db)
):
    return delivery_agent_service.create_agent(db, agent)


@router.get("/delivery-agents", response_model=list[DeliveryAgentResponse])
def get_agents(
    db: Session = Depends(get_db)
):
    return delivery_agent_service.get_agents(db)


@router.put("/delivery-agents/{agent_id}", response_model=DeliveryAgentResponse)
def update_agent(
    agent_id: int,
    agent: DeliveryAgentUpdate,
    db: Session = Depends(get_db)
):
    updated = delivery_agent_service.update_agent(
        db,
        agent_id,
        agent
    )

    if not updated:
        raise HTTPException(404, "Agent not found")

    return updated


@router.delete("/delivery-agents/{agent_id}")
def delete_agent(
    agent_id: int,
    db: Session = Depends(get_db)
):
    deleted = delivery_agent_service.delete_agent(
        db,
        agent_id
    )

    if not deleted:
        raise HTTPException(404, "Agent not found")

    return {"message": "Delivery Agent deleted"}