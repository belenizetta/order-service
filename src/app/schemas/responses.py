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

class UserServiceBaseURL(BaseModel):
    url: str

class OrderService(BaseModel):
    user_service_base_url: UserServiceBaseURL

class OrderReadWithUser(OrderRead):
    user: User | None = None