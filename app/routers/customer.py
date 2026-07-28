from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.constants import ROLE_CUSTOMER
from app.dependencies.dependencies import get_db, require_roles

from app.schemas.restaurant_admin.restaurant import RestaurantResponse
from app.schemas.restaurant_admin.menu_item import MenuItemResponse
from app.schemas.restaurant_admin.order import OrderResponse
from app.schemas.customer.address import (
    AddressCreate,
    AddressUpdate,
    AddressResponse,
)
from app.schemas.customer.cart import (
    CartItemAdd,
    CartItemUpdate,
    CartResponse,
    CartItemResponse,
)
from app.schemas.customer.order import OrderCreate
from app.schemas.customer.payment import PaymentCreate, PaymentResponse
from app.schemas.customer.feedback import (
    FeedbackCreate,
    FeedbackUpdate,
    FeedbackResponse,
)

from app.services.super_admin import restaurant_service
from app.services.restaurant_admin import menu_item_service
from app.services.customer import (
    address_service,
    cart_service,
    order_service,
    payment_service,
    feedback_service,
)

router = APIRouter(
    prefix="/customer",
    tags=["Customer"],
    dependencies=[Depends(require_roles(ROLE_CUSTOMER))],
)

# ---------------- RESTAURANTS (browse) ---------------- #

@router.get("/restaurants", response_model=list[RestaurantResponse])
def browse_restaurants(db: Session = Depends(get_db)):
    return restaurant_service.get_restaurants(db)


@router.get("/restaurants/{restaurant_id}", response_model=RestaurantResponse)
def browse_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    restaurant = restaurant_service.get_restaurant_by_id(db, restaurant_id)

    if not restaurant:
        raise HTTPException(404, "Restaurant not found")

    return restaurant

# ---------------- MENU (browse) ---------------- #

@router.get("/menu-items", response_model=list[MenuItemResponse])
def browse_menu(
    restaurant_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return menu_item_service.get_menu_items(
        db,
        restaurant_id=restaurant_id,
        skip=skip,
        limit=limit,
    )


@router.get("/menu-items/{item_id}", response_model=MenuItemResponse)
def browse_menu_item(item_id: int, db: Session = Depends(get_db)):
    item = menu_item_service.get_menu_item(db, item_id)

    if not item:
        raise HTTPException(404, "Menu Item not found")

    return item

# ---------------- ADDRESSES ---------------- #

@router.post("/addresses", response_model=AddressResponse)
def create_address(address: AddressCreate, db: Session = Depends(get_db)):
    return address_service.create_address(db, address)


@router.get("/addresses", response_model=list[AddressResponse])
def list_addresses(
    user_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    return address_service.get_addresses(db, user_id)


@router.get("/addresses/{address_id}", response_model=AddressResponse)
def get_address(address_id: int, db: Session = Depends(get_db)):
    address = address_service.get_address(db, address_id)

    if not address:
        raise HTTPException(404, "Address not found")

    return address


@router.put("/addresses/{address_id}", response_model=AddressResponse)
def update_address(
    address_id: int,
    address: AddressUpdate,
    db: Session = Depends(get_db),
):
    updated = address_service.update_address(db, address_id, address)

    if not updated:
        raise HTTPException(404, "Address not found")

    return updated


@router.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):
    deleted = address_service.delete_address(db, address_id)

    if not deleted:
        raise HTTPException(404, "Address not found")

    return {"message": "Address deleted successfully"}

# ---------------- CART ---------------- #

@router.post("/cart/items", response_model=CartResponse)
def add_to_cart(payload: CartItemAdd, db: Session = Depends(get_db)):
    return cart_service.add_to_cart(db, payload)


@router.get("/cart/{user_id}", response_model=CartResponse)
def get_cart(user_id: int, db: Session = Depends(get_db)):
    cart = cart_service.get_cart(db, user_id)

    if not cart:
        raise HTTPException(404, "Cart not found")

    return cart


@router.put("/cart/items/{cart_item_id}", response_model=CartItemResponse)
def update_cart_item(
    cart_item_id: int,
    payload: CartItemUpdate,
    db: Session = Depends(get_db),
):
    updated = cart_service.update_cart_item(db, cart_item_id, payload)

    if not updated:
        raise HTTPException(404, "Cart item not found")

    return updated


@router.delete("/cart/items/{cart_item_id}")
def remove_cart_item(cart_item_id: int, db: Session = Depends(get_db)):
    removed = cart_service.remove_cart_item(db, cart_item_id)

    if not removed:
        raise HTTPException(404, "Cart item not found")

    return {"message": "Cart item removed"}


@router.delete("/cart/{user_id}")
def clear_cart(user_id: int, db: Session = Depends(get_db)):
    cleared = cart_service.clear_cart(db, user_id)

    if not cleared:
        raise HTTPException(404, "Cart not found")

    return {"message": "Cart cleared"}

# ---------------- ORDERS ---------------- #

@router.post("/orders", response_model=OrderResponse)
def place_order(order: OrderCreate, db: Session = Depends(get_db)):
    return order_service.place_order(db, order)


@router.get("/orders/user/{user_id}", response_model=list[OrderResponse])
def get_orders(user_id: int, db: Session = Depends(get_db)):
    return order_service.get_orders(db, user_id)


@router.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = order_service.get_order(db, order_id)

    if not order:
        raise HTTPException(404, "Order not found")

    return order


@router.patch("/orders/{order_id}/cancel", response_model=OrderResponse)
def cancel_order(order_id: int, db: Session = Depends(get_db)):
    order = order_service.cancel_order(db, order_id)

    if not order:
        raise HTTPException(404, "Order not found")

    return order

# ---------------- PAYMENTS ---------------- #

@router.post("/payments", response_model=PaymentResponse)
def make_payment(payment: PaymentCreate, db: Session = Depends(get_db)):
    return payment_service.make_payment(db, payment)


@router.get("/payments", response_model=list[PaymentResponse])
def list_payments(db: Session = Depends(get_db)):
    return payment_service.get_payments(db)


@router.get("/payments/{order_id}", response_model=PaymentResponse)
def get_payment(order_id: int, db: Session = Depends(get_db)):
    payment = payment_service.get_payment_by_order(db, order_id)

    if not payment:
        raise HTTPException(404, "Payment not found")

    return payment

# ---------------- FEEDBACK ---------------- #

@router.post("/feedback", response_model=FeedbackResponse)
def create_feedback(feedback: FeedbackCreate, db: Session = Depends(get_db)):
    return feedback_service.create_feedback(db, feedback)


@router.get("/feedback", response_model=list[FeedbackResponse])
def list_feedback(db: Session = Depends(get_db)):
    return feedback_service.get_all_feedback(db)


@router.get(
    "/feedback/restaurant/{restaurant_id}",
    response_model=list[FeedbackResponse],
)
def list_feedback_by_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db),
):
    return feedback_service.get_feedback_by_restaurant(db, restaurant_id)


@router.put("/feedback/{feedback_id}", response_model=FeedbackResponse)
def update_feedback(
    feedback_id: int,
    feedback: FeedbackUpdate,
    db: Session = Depends(get_db),
):
    updated = feedback_service.update_feedback(db, feedback_id, feedback)

    if not updated:
        raise HTTPException(404, "Feedback not found")

    return updated


@router.delete("/feedback/{feedback_id}")
def delete_feedback(feedback_id: int, db: Session = Depends(get_db)):
    deleted = feedback_service.delete_feedback(db, feedback_id)

    if not deleted:
        raise HTTPException(404, "Feedback not found")

    return {"message": "Feedback deleted"}
