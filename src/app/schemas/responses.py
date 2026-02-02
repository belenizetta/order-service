from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool  # Add this field
    status: str

class OrderRead(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int
    price: float
    status: str
    user: User | None = None