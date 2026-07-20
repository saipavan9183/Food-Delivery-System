from sqlalchemy.orm import Session

from app.core.constants import ROLE_DELIVERY_AGENT
from app.core.database import SessionLocal
from app.core.security import get_password_hash
from app.models.user import User
from app.services.auth_service import get_role_by_name, get_user_by_email


def seed_delivery_agent():

    db: Session = SessionLocal()

    try:
        if get_user_by_email(db, "delivery@gmail.com"):
            print("Delivery Agent already exists.")
            return

        role = get_role_by_name(db, ROLE_DELIVERY_AGENT)

        if role is None:
            print(f"'{ROLE_DELIVERY_AGENT}' role not found. Run seed_roles first.")
            return

        user = User(
            first_name="Delivery",
            last_name="Agent",
            email="delivery@gmail.com",
            password_hash=get_password_hash("delivery@123"),
            phone="9236789762",
            role_id=role.role_id,
        )

        db.add(user)
        db.commit()

        print("Delivery Agent created successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_delivery_agent()
