from pydantic import BaseModel, Field

class User(BaseModel):
    id: int = Field(..., gt=0)
    name: str = Field(..., min_length=1)
    email: str = Field(..., min_length=1)
    is_active: bool = Field(..., default=True)  # Add this field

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