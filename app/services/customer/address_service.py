from typing import Optional

from sqlalchemy.orm import Session

from app.models.user_address import UserAddress
from app.schemas.customer.address import AddressCreate, AddressUpdate


def create_address(db: Session, address: AddressCreate):

    db_address = UserAddress(**address.model_dump())

    db.add(db_address)
    db.commit()
    db.refresh(db_address)

    return db_address


def get_addresses(db: Session, user_id: Optional[int] = None):

    query = db.query(UserAddress)

    if user_id is not None:
        query = query.filter(UserAddress.user_id == user_id)

    return query.all()


def get_address(db: Session, address_id: int):

    return db.query(UserAddress).filter(
        UserAddress.address_id == address_id
    ).first()


def update_address(db: Session, address_id: int, address: AddressUpdate):

    db_address = get_address(db, address_id)

    if not db_address:
        return None

    for key, value in address.model_dump(exclude_unset=True).items():
        setattr(db_address, key, value)

    db.commit()
    db.refresh(db_address)

    return db_address


def delete_address(db: Session, address_id: int):

    db_address = get_address(db, address_id)

    if not db_address:
        return None

    db.delete(db_address)
    db.commit()

    return db_address
