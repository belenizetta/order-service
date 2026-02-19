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

class UserService:
    def __init__(self, base_url):
        self.base_url = base_url

    def get_user_order(self, user_id):
        # Simulate fetching order from external service
        return f"Order for user {user_id} from {self.base_url}"

# Usage
order_service = UserService("http://order-service:8080")
print(order_service.get_user_order(123))