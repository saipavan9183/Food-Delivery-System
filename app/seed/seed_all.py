from app.seed.seed_roles import seed_roles
from app.seed.seed_super_admin import seed_super_admin


def seed_all():
    seed_roles()
    seed_super_admin()


if __name__ == "__main__":
    seed_all()