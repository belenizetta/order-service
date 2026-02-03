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
        pass

class OrderController:
    def __init__(self, order_service):
        self.order_service = order_service

    def create_order(self, order_data):
        # Extract stock validation logic from OrderCreate
        if not self.order_service.validate_stock(order_data.product_id, order_data.quantity):
            raise ValueError("Insufficient stock")

        # Delegate to service for actual order creation
        return self.order_service.create_order(order_data)