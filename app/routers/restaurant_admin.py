from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional

from app.dependencies.dependencies import get_db, require_roles

from app.schemas.restaurant_admin.menu_item import (
    MenuItemCreate,
    MenuItemUpdate,
    MenuItemResponse
)

from app.schemas.restaurant_admin.order import (
    OrderStatusUpdate,
    OrderResponse
)

from app.services.restaurant_admin import (
    menu_item_service,
    order_service
)

router = APIRouter(
    prefix="/restaurant-admin",
    tags=["Restaurant Admin"],
    dependencies=[Depends(require_roles("Restaurant Admin"))]
)

# ---------------- MENU ---------------- #

@router.post("/menu-items", response_model=MenuItemResponse)
def create_menu_item(
    item: MenuItemCreate,
    db: Session = Depends(get_db)
):
    return menu_item_service.create_menu_item(db, item)


@router.get("/menu-items", response_model=list[MenuItemResponse])
def get_menu_items(
    restaurant_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return menu_item_service.get_menu_items(
        db,
        restaurant_id=restaurant_id,
        skip=skip,
        limit=limit
    )


@router.get("/menu-items/{item_id}", response_model=MenuItemResponse)
def get_menu_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    item = menu_item_service.get_menu_item(
        db,
        item_id
    )

    if not item:
        raise HTTPException(404, "Menu Item not found")

    return item


@router.put("/menu-items/{item_id}", response_model=MenuItemResponse)
def update_menu_item(
    item_id: int,
    item: MenuItemUpdate,
    db: Session = Depends(get_db)
):
    updated = menu_item_service.update_menu_item(
        db,
        item_id,
        item
    )

    if not updated:
        raise HTTPException(404, "Menu Item not found")

    return updated


@router.delete("/menu-items/{item_id}")
def delete_menu_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    deleted = menu_item_service.delete_menu_item(
        db,
        item_id
    )

    if not deleted:
        raise HTTPException(404, "Menu Item not found")

    return {"message": "Menu Item deleted"}


@router.patch("/menu-items/{item_id}/availability", response_model=MenuItemResponse)
def update_availability(
    item_id: int,
    status: bool,
    db: Session = Depends(get_db)
):
    item = menu_item_service.update_availability(
        db,
        item_id,
        status
    )

    if not item:
        raise HTTPException(404, "Menu Item not found")

    return item

# ---------------- ORDERS ---------------- #

@router.get("/orders", response_model=list[OrderResponse])
def get_orders(
    restaurant_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return order_service.get_orders(
        db,
        restaurant_id=restaurant_id,
        skip=skip,
        limit=limit
    )


@router.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    order = order_service.get_order(
        db,
        order_id
    )

    if not order:
        raise HTTPException(404, "Order not found")

    return order


@router.patch("/orders/{order_id}", response_model=OrderResponse)
def update_status(
    order_id: int,
    data: OrderStatusUpdate,
    db: Session = Depends(get_db)
):
    order = order_service.update_order_status(
        db,
        order_id,
        data.order_status
    )

    if not order:
        raise HTTPException(404, "Order not found")

    return order