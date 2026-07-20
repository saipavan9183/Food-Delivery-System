from typing import Optional

from sqlalchemy.orm import Session

from app.models.menu_item import MenuItem
from app.schemas.restaurant_admin.menu_item import (
    MenuItemCreate,
    MenuItemUpdate
)


def create_menu_item(db: Session, item: MenuItemCreate):

    db_item = MenuItem(**item.model_dump())

    db.add(db_item)

    db.commit()

    db.refresh(db_item)

    return db_item


def get_menu_items(
    db: Session,
    restaurant_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100
):

    query = db.query(MenuItem)

    if restaurant_id is not None:
        query = query.filter(MenuItem.restaurant_id == restaurant_id)

    return query.offset(skip).limit(limit).all()


def get_menu_item(db: Session, item_id: int):

    return db.query(MenuItem).filter(
        MenuItem.item_id == item_id
    ).first()


def update_menu_item(
    db: Session,
    item_id: int,
    item: MenuItemUpdate
):

    db_item = get_menu_item(db, item_id)

    if not db_item:
        return None

    update_data = item.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_item, key, value)

    db.commit()

    db.refresh(db_item)

    return db_item


def delete_menu_item(db: Session, item_id: int):

    db_item = get_menu_item(db, item_id)

    if not db_item:
        return None

    db.delete(db_item)

    db.commit()

    return db_item


def update_availability(
    db: Session,
    item_id: int,
    status: bool
):

    item = get_menu_item(db, item_id)

    if not item:
        return None

    item.is_available = status

    db.commit()

    db.refresh(item)

    return item