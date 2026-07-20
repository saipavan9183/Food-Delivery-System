from fastapi import FastAPI

from app.routers import (
    auth,
    super_admin,
    restaurant_admin,
    customer,
    delivery_agent,
)

app = FastAPI(
    title="Phoenix Delivery API"
)

app.include_router(auth.router)
app.include_router(super_admin.router)
app.include_router(restaurant_admin.router)
app.include_router(customer.router)
app.include_router(delivery_agent.router)


@app.get("/")
def home():
    return {
        "message": "Phoenix Delivery API Running Successfully"
    }
