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

class StockService:
    def __init__(self, db):
        self.db = db

    def check_stock(self, product_id, quantity):
        # Implement stock check logic here
        # For example, query the database to check stock availability
        # Return True if stock is available, False otherwise
        pass

def create_order(user_id, product_id, quantity, db):
    stock_service = StockService(db)
    if not stock_service.check_stock(product_id, quantity):
        raise ValueError("Insufficient stock")

    order = Order(
        user_id=user_id,
        product_id=product_id,
        quantity=quantity,
        price=10.0,  # Example price
        status="created"
    )
    db.add(order)
    db.commit()
    return order