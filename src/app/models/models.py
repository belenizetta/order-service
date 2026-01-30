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

def validate_email(email):
    # Implement your email validation logic here
    # For example, using a regular expression or a library like email-validator
    # For the sake of this example, we'll assume a simple check
    return email.endswith("@example.com")

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    product_id = Column(Integer, nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    status = Column(String(32), nullable=False, default="created")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    @property
    def user(self):
        # Assuming a User model exists and can be retrieved by user_id
        from app.models import User
        return User.query.get(self.user_id)

    @property
    def product(self):
        # Assuming a Product model exists and can be retrieved by product_id
        from app.models import Product
        return Product.query.get(self.product_id)

    def validate(self):
        if not self.user or not self.product:
            return False
        if not validate_email(self.user.email):
            return False
        return True