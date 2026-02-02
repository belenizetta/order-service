from fastapi import FastAPI
from .api.router import router
from .services.user_client import user_client_lifespan
from .services.order_validation import validate_order_stock

app = FastAPI(title="order-service", version="1.0.0")

app.router.lifespan_context = user_client_lifespan

app.include_router(router)


@app.post("/orders/")
async def create_order(order: dict):
    # Validate stock before creating the order
    if not validate_order_stock(order):
        return {"error": "Insufficient stock for the order."}, 400

    # Create the order
    # ...

    return {"message": "Order created successfully."}