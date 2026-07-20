from sqlalchemy.orm import Session

from app.core.constants import ROLE_RESTAURANT_ADMIN
from app.core.database import SessionLocal
from app.core.security import get_password_hash
from app.models.user import User
from app.services.auth_service import get_role_by_name, get_user_by_email


def seed_restaurant_admin():

    db: Session = SessionLocal()

    try:
        if get_user_by_email(db, "restaurant@gmail.com"):
            print("Restaurant Admin already exists.")
            return

        role = get_role_by_name(db, ROLE_RESTAURANT_ADMIN)

        if role is None:
            print(f"'{ROLE_RESTAURANT_ADMIN}' role not found. Run seed_roles first.")
            return

        user = User(
            first_name="Restaurant",
            last_name="Admin",
            email="restaurant@gmail.com",
            password_hash=get_password_hash("restaurant@123"),
            phone="9524057555",
            role_id=role.role_id,
        )

        db.add(user)
        db.commit()

        print("Restaurant Admin created successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_restaurant_admin()
