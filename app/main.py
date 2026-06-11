from fastapi import FastAPI

from app.db.mongodb import db
from app.routes.auth import router as auth_router
from app.routes.users import router as users_router
from app.routes.products import router as products_router
from app.routes.cart import (
    router as cart_router
)
from app.routes.orders import (
    router as orders_router
)
from app.routes.complaints import (
    router as complaints_router
)

from app.routes.upload_router import (
    router as upload_router
)

app = FastAPI(
    title="E-Commerce Backend API"
)
app.include_router(complaints_router)

app.include_router(auth_router)
app.include_router(products_router)
app.include_router(users_router)
app.include_router(cart_router)
app.include_router(orders_router)
app.include_router(upload_router)

@app.get("/")
def root():
    return {
        "message": "API is running"
    }


@app.get("/health/db")
def database_health():
    db.command("ping")
    return {
        "status": "MongoDB connected"
    }