# src/models/user.py
from pydantic import BaseModel, Field

class User(BaseModel):
    id: int = Field(..., description="Unique identifier for the user")
    name: str = Field(..., description="Name of the user")
    email: str = Field(..., description="Email address of the user")
    is_active: bool = Field(..., description="Indicates if the user is active")