from sqlalchemy.orm import Session

from app.core.constants import ALL_ROLES
from app.core.database import SessionLocal
from app.models.role import Role


def normalize_role_name(role_name: str | None) -> str:
    return (role_name or "").strip().upper()


def seed_roles():

    db: Session = SessionLocal()

    try:
        existing_roles = {
            normalize_role_name(role.role_name): role
            for role in db.query(Role).all()
        }

        for role_name in ALL_ROLES:
            normalized_role_name = normalize_role_name(role_name)
            existing = existing_roles.get(normalized_role_name)

            if existing:
                if existing.role_name != normalized_role_name:
                    existing.role_name = normalized_role_name
                print(f"Role '{normalized_role_name}' already exists.")
                continue

            db.add(Role(role_name=normalized_role_name))
            print(f"Role '{normalized_role_name}' created.")

        db.commit()

    finally:
        db.close()


if __name__ == "__main__":
    seed_roles()
