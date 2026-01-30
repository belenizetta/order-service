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

def validate_email(email):
    # Implement your email validation logic here
    # For example, using a library like `email-validator`
    import email_validator
    try:
        email_validator.validate_email(email)
        return True
    except email_validator.EmailNotValidError:
        return False

# Update the router to import and use the validate_email function
from src.app.schemas.requests import OrderCreate, OrderUpdate
from src.app.utils import validate_email

class UserRouter:
    def create_order(self, order_data: OrderCreate):
        if not validate_email(order_data.user_id):
            raise ValueError("Invalid email address")
        # Rest of the logic to create the order
        pass

    def update_order(self, order_data: OrderUpdate):
        if not validate_email(order_data.user_id):
            raise ValueError("Invalid email address")
        # Rest of the logic to update the order
        pass