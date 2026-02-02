from pydantic import BaseModel, ValidationError
from fastapi import HTTPException, status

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

class UserAlreadyExistsError(Exception):
    pass

def register_user(user_data: User) -> User:
    try:
        # Check if the email already exists in the database
        existing_user = User.query.filter_by(email=user_data.email).first()
        if existing_user:
            raise UserAlreadyExistsError("Email already exists")
        
        # Create a new user
        new_user = User(**user_data.dict())
        new_user.save()
        return new_user
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except UserAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))