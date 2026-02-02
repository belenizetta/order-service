from pydantic import BaseModel, Field, ValidationError
from typing import Optional

class OrderCreate(BaseModel):
    user_id: int = Field(..., gt=0)
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)
    price: float = Field(..., gt=0)

class OrderUpdate(BaseModel):
    product_id: Optional[int] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, gt=0)
    price: Optional[float] = Field(None, gt=0)
    status: Optional[str] = None

class OrderService:
    def __init__(self, user_repo, product_repo):
        self.user_repo = user_repo
        self.product_repo = product_repo

    def create_order(self, order_data: OrderCreate):
        try:
            # Check if the user exists
            user = self.user_repo.get_user(order_data.user_id)
            if not user:
                raise ValueError("User does not exist")

            # Check if the product exists
            product = self.product_repo.get_product(order_data.product_id)
            if not product:
                raise ValueError("Product does not exist")

            # Create the order
            order = self.user_repo.create_order(user, product, order_data.quantity, order_data.price)
            return order
        except ValueError as e:
            raise ValidationError({"detail": str(e)})

    def update_order(self, order_id: int, order_data: OrderUpdate):
        try:
            # Get the order
            order = self.user_repo.get_order(order_id)
            if not order:
                raise ValueError("Order does not exist")

            # Update the order
            updated_order = self.user_repo.update_order(order, order_data)
            return updated_order
        except ValueError as e:
            raise ValidationError({"detail": str(e)})

    def delete_order(self, order_id: int):
        try:
            # Get the order
            order = self.user_repo.get_order(order_id)
            if not order:
                raise ValueError("Order does not exist")

            # Delete the order
            self.user_repo.delete_order(order)
        except ValueError as e:
            raise ValidationError({"detail": str(e)})