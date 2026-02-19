from pydantic import BaseModel, Field

class OrderCreate(BaseModel):
    user_id: int = Field(..., gt=0)
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)
    price: float = Field(..., gt=0)

class OrderUpdate(BaseModel):
    product_id: int | None = Field(None, gt=0)
    quantity: int | None = Field(None, gt=0)
    price: float | None = Field(None, gt=0)
    status: str | None = None

class OrderService:
    def validate_stock(self, product_id, quantity):
        # Implement stock validation logic here
        # For example, check if stock is sufficient
        return True  # Placeholder return value

class OrderController:
    def __init__(self, order_service):
        self.order_service = order_service

    def create_order(self, order_data: OrderCreate):
        # Validate stock before creating the order
        if not self.order_service.validate_stock(order_data.product_id, order_data.quantity):
            raise ValueError("Insufficient stock")

        # Create the order using the validated data
        # ...

    def update_order(self, order_id, order_data: OrderUpdate):
        # Validate stock before updating the order
        if not self.order_service.validate_stock(order_data.product_id, order_data.quantity):
            raise ValueError("Insufficient stock")

        # Update the order using the validated data
        # ...