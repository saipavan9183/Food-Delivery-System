"""Application-wide constants.

Canonical role names. The Backend project is the source of truth for role
strings (matching the existing super_admin / restaurant_admin routers), so the
consolidated project standardises on these values everywhere: auth, role
guards and seeds.
"""

ROLE_SUPER_ADMIN = "SUPER_ADMIN"
ROLE_RESTAURANT_ADMIN = "RESTAURANT_ADMIN"
ROLE_CUSTOMER = "CUSTOMER"
ROLE_DELIVERY_AGENT = "DELIVERY_AGENT"

ALL_ROLES = (
    ROLE_SUPER_ADMIN,
    ROLE_RESTAURANT_ADMIN,
    ROLE_DELIVERY_AGENT,
    ROLE_CUSTOMER,
)
