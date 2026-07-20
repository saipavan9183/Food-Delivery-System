from sqlalchemy.orm import Session

from app.models.cart import Cart
from app.models.cart_item import CartItem
from app.schemas.customer.cart import CartItemAdd, CartItemUpdate


def _get_or_create_cart(
    db: Session,
    user_id: int,
    restaurant_id: int,
) -> Cart:

    cart = db.query(Cart).filter(Cart.user_id == user_id).first()

    if cart is None:
        cart = Cart(user_id=user_id, restaurant_id=restaurant_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)

    return cart


def add_to_cart(db: Session, payload: CartItemAdd):

    cart = _get_or_create_cart(
        db,
        payload.user_id,
        payload.restaurant_id,
    )

    cart_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.cart_id,
        CartItem.item_id == payload.item_id,
    ).first()

    if cart_item:
        cart_item.quantity += payload.quantity
    else:
        cart_item = CartItem(
            cart_id=cart.cart_id,
            item_id=payload.item_id,
            quantity=payload.quantity,
        )
        db.add(cart_item)

    db.commit()
    db.refresh(cart)

    return cart


def get_cart(db: Session, user_id: int):

    return db.query(Cart).filter(Cart.user_id == user_id).first()


def update_cart_item(
    db: Session,
    cart_item_id: int,
    payload: CartItemUpdate,
):

    cart_item = db.query(CartItem).filter(
        CartItem.cart_item_id == cart_item_id
    ).first()

    if not cart_item:
        return None

    cart_item.quantity = payload.quantity

    db.commit()
    db.refresh(cart_item)

    return cart_item


def remove_cart_item(db: Session, cart_item_id: int):

    cart_item = db.query(CartItem).filter(
        CartItem.cart_item_id == cart_item_id
    ).first()

    if not cart_item:
        return None

    db.delete(cart_item)
    db.commit()

    return cart_item


def clear_cart(db: Session, user_id: int):

    cart = get_cart(db, user_id)

    if not cart:
        return None

    db.query(CartItem).filter(
        CartItem.cart_id == cart.cart_id
    ).delete()

    db.commit()
    db.refresh(cart)

    return cart
