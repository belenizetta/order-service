from fastapi import FastAPI
from .api.router import router
from .services.user_client import user_client_lifespan
from .services.order_validation import validate_order

app = FastAPI(title="order-service", version="1.0.0")

app.router.lifespan_context = user_client_lifespan

app.include_router(router)

# Function to validate order
async def validate_order(order_data):
    # Implement your validation logic here
    # For example, check stock availability, format of order data, etc.
    # Return True if valid, False otherwise
    pass

# Move validation logic to a separate service
@app.post("/orders", response_model=None)
async def create_order(order_data: dict):
    # Validate the order data
    if not await validate_order(order_data):
        return {"error": "Invalid order data"}

    # Process the order (e.g., save to database, send to payment gateway, etc.)
    # ...

    return {"message": "Order created successfully"}