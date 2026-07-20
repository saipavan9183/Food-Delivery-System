from sqlalchemy.orm import Session

from app.models.restaurant import Restaurant
from app.schemas.super_admin.restaurant import (
    RestaurantCreate,
    RestaurantUpdate,
)


def create_restaurant(db: Session, restaurant: RestaurantCreate):

    db_restaurant = Restaurant(**restaurant.model_dump())

    db.add(db_restaurant)
    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant


def get_restaurants(db: Session):

    return db.query(Restaurant).all()


def get_restaurant_by_id(db: Session, restaurant_id: int):

    return db.query(Restaurant).filter(
        Restaurant.restaurant_id == restaurant_id
    ).first()


def update_restaurant(
    db: Session,
    restaurant_id: int,
    restaurant: RestaurantUpdate
):

    db_restaurant = get_restaurant_by_id(db, restaurant_id)

    if not db_restaurant:
        return None

    update_data = restaurant.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_restaurant, key, value)

    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant


def delete_restaurant(db: Session, restaurant_id: int):

    db_restaurant = get_restaurant_by_id(db, restaurant_id)

    if not db_restaurant:
        return None

    db.delete(db_restaurant)
    db.commit()

    return db_restaurant


def approve_restaurant(db: Session, restaurant_id: int):

    restaurant = get_restaurant_by_id(db, restaurant_id)

    if not restaurant:
        return None

    restaurant.status = "Approved"

    db.commit()
    db.refresh(restaurant)

    return restaurant


def reject_restaurant(db: Session, restaurant_id: int):

    restaurant = get_restaurant_by_id(db, restaurant_id)

    if not restaurant:
        return None

    restaurant.status = "Rejected"

    db.commit()
    db.refresh(restaurant)

    return restaurant