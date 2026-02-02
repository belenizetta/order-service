# src/order_service/order_service.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

class Order(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int

class OrderService:
    def __init__(self, user_service):
        self.user_service = user_service

    def create_order(self, order: Order):
        # Validate stock before creating order
        if not self.user_service.has_stock(order.user_id, order.product_id, order.quantity):
            raise HTTPException(status_code=400, detail="Insufficient stock")

        # Create order in database
        # (Assuming a database connection is established and the order is inserted)

        return {"message": "Order created successfully"}

# src/order_service/user_service.py
class UserService:
    def has_stock(self, user_id, product_id, quantity):
        # Simulate stock check
        # (Assuming a database connection is established and the stock is checked)

        return True  # For demonstration, assume stock is always available

# src/order_service/main.py
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

class Order(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int

class OrderService:
    def __init__(self, user_service):
        self.user_service = user_service

    def create_order(self, order: Order):
        # Validate stock before creating order
        if not self.user_service.has_stock(order.user_id, order.product_id, order.quantity):
            raise HTTPException(status_code=400, detail="Insufficient stock")

        # Create order in database
        # (Assuming a database connection is established and the order is inserted)

        return {"message": "Order created successfully"}

# src/order_service/alembic.ini
[alembic]
script_location = src/order_service/migrations
revision_id = abc123
autogenerate = True
compare_type = auto

# src/order_service/migrations/versions/abc123.py
from alembic import op
import sqlalchemy as sa

def upgrade():
    # Create order table
    op.create_table(
        'orders',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('product_id', sa.Integer(), nullable=False),
        sa.Column('quantity', sa.Integer(), nullable=False)
    )

def downgrade():
    # Drop order table
    op.drop_table('orders')