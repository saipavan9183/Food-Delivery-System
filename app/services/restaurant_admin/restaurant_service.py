from sqlalchemy.orm import Session

from app.models.restaurant import Restaurant
from app.schemas.restaurant_admin.restaurant import RestaurantCreate


def create_restaurant(
    db: Session,
    restaurant: RestaurantCreate,
    restaurant_admin_id: int,
) -> Restaurant:
    """Create a pending restaurant owned by the authenticated restaurant admin."""
    db_restaurant = Restaurant(
        **restaurant.model_dump(),
        user_id=restaurant_admin_id,
        created_by=restaurant_admin_id,
        status="Pending",
    )

    db.add(db_restaurant)
    db.commit()
    db.refresh(db_restaurant)

    return db_restaurant
