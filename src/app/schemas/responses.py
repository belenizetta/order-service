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

class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int
    price: float
    status: str

class OrderCreateResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int
    price: float
    status: str
    user: User | None = None

class OrderUpdate(BaseModel):
    id: int
    user_id: int | None = None
    product_id: int | None = None
    quantity: int | None = None
    price: float | None = None
    status: str | None = None

class OrderUpdateResponse(BaseModel):
    id: int
    user_id: int | None = None
    product_id: int | None = None
    quantity: int | None = None
    price: float | None = None
    status: str | None = None

class OrderDeleteResponse(BaseModel):
    id: int
    user_id: int | None = None
    product_id: int | None = None
    quantity: int | None = None
    price: float | None = None
    status: str | None = None