from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    product_id = Column(Integer, nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    status = Column(String(32), nullable=False, default="created")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

class OrderService:
    def validate_stock(self, order):
        # Implement stock validation logic here
        # For example, check if the product has enough stock
        pass

class OrderController:
    def __init__(self, order_service):
        self.order_service = order_service

    def create_order(self, order_data):
        # Validate stock before creating the order
        self.order_service.validate_stock(order_data)
        # Create the order in the database
        # ...