from sqlalchemy.orm import Session

from app.core.constants import ALL_ROLES
from app.core.database import SessionLocal
from app.models.role import Role


def seed_roles():

    db: Session = SessionLocal()

    try:
        for role_name in ALL_ROLES:
            existing = db.query(Role).filter(
                Role.role_name == role_name
            ).first()

            if existing:
                print(f"Role '{role_name}' already exists.")
                continue

            db.add(Role(role_name=role_name))
            print(f"Role '{role_name}' created.")

        db.commit()

    finally:
        db.close()


if __name__ == "__main__":
    seed_roles()
