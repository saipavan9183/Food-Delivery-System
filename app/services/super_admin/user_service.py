from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.role import Role
from app.schemas.super_admin.user import RestaurantAdminCreate
from app.core.constants import ROLE_RESTAURANT_ADMIN
from app.core.security import get_password_hash


def create_restaurant_admin(
    db: Session,
    restaurant_admin: RestaurantAdminCreate
) -> User:
    """
    Create a Restaurant Admin user.
    """

    # Check if email already exists
    existing_user = (
        db.query(User)
        .filter(User.email == restaurant_admin.email)
        .first()
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered."
        )

    # Get Restaurant Admin role
    restaurant_admin_role = (
        db.query(Role)
        .filter(Role.role_name == ROLE_RESTAURANT_ADMIN)
        .first()
    )

    if not restaurant_admin_role:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Restaurant Admin role is not configured."
        )

    # Create new user
    new_user = User(
        role_id=restaurant_admin_role.role_id,
        first_name=restaurant_admin.first_name,
        last_name=restaurant_admin.last_name,
        email=restaurant_admin.email,
        password_hash=get_password_hash(restaurant_admin.password),
        phone=restaurant_admin.phone
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user