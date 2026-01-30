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
    # For example, using a regular expression or a library like email-validator
    # This is just a placeholder for demonstration
    return True  # Replace with actual validation logic

class UserSchema(BaseModel):
    id: int
    name: str
    email: str
    status: str

class OrderReadSchema(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int
    price: float
    status: str
    user: UserSchema | None = None

class UserRouter:
    def __init__(self, user_service):
        self.user_service = user_service

    def get_user(self, user_id):
        user = self.user_service.get_user(user_id)
        if not user:
            return None
        return UserSchema.from_orm(user)

class OrderRouter:
    def __init__(self, order_service):
        self.order_service = order_service

    def get_order(self, order_id):
        order = self.order_service.get_order(order_id)
        if not order:
            return None
        return OrderReadSchema.from_orm(order)