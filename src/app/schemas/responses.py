from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    email: str
    status: str

class OrderRead(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int
    price: float
    status: str
    user: User | None = None

def validate_email(email):
    # Implement your email validation logic here
    # For example, using a regular expression
    import re
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email) is not None

# Update the router to import and use the validate_email function
from src.app.schemas.responses import User, OrderRead
from src.app.utils import validate_email

class UserRouter:
    def get_user(self, user_id: int):
        # Fetch user from database
        user = User(id=user_id, name="John Doe", email="john.doe@example.com", status="active")
        # Validate the email
        if not validate_email(user.email):
            raise ValueError("Invalid email")
        return user

    def create_order(self, user_id: int, product_id: int, quantity: int, price: float):
        # Create order in database
        order = OrderRead(id=1, user_id=user_id, product_id=product_id, quantity=quantity, price=price, status="pending")
        # Validate the email
        if not validate_email(order.user.email):
            raise ValueError("Invalid email")
        return order