"""Seed roles and the default admin/agent users in the correct order."""

from app.seed.seed_delivery_agent import seed_delivery_agent
from app.seed.seed_restaurant_admin import seed_restaurant_admin
from app.seed.seed_roles import seed_roles
from app.seed.seed_super_admin import seed_super_admin


def seed_all():
    seed_roles()
    seed_super_admin()
    seed_restaurant_admin()
    seed_delivery_agent()


if __name__ == "__main__":
    seed_all()
