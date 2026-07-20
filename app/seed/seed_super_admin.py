from sqlalchemy.orm import Session

from app.core.constants import ROLE_SUPER_ADMIN
from app.core.database import SessionLocal
from app.core.security import get_password_hash
from app.models.user import User
from app.services.auth_service import get_role_by_name, get_user_by_email


def seed_super_admin():

    db: Session = SessionLocal()

    try:
        if get_user_by_email(db, "superadmin@gmail.com"):
            print("Super Admin already exists.")
            return

        role = get_role_by_name(db, ROLE_SUPER_ADMIN)

        if role is None:
            print(f"'{ROLE_SUPER_ADMIN}' role not found. Run seed_roles first.")
            return

        user = User(
            first_name="Super",
            last_name="Admin",
            email="superadmin@gmail.com",
            password_hash=get_password_hash("super@123"),
            phone="7904088015",
            role_id=role.role_id,
        )

        db.add(user)
        db.commit()

        print("Super Admin created successfully.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_super_admin()
