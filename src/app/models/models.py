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
    # This is a placeholder for the actual validation logic
    return True  # Placeholder return value

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False, index=True)
    product_id = Column(Integer, nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    status = Column(String(32), nullable=False, default="created")
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    @classmethod
    def create_order(cls, user_id, product_id, quantity, price):
        order = cls(user_id=user_id, product_id=product_id, quantity=quantity, price=price)
        order.status = "pending"
        order.created_at = func.now()
        return order

    @classmethod
    def update_order(cls, order_id, status):
        order = cls.query.get(order_id)
        if order:
            order.status = status
            order.updated_at = func.now()
            return order
        return None

    @classmethod
    def delete_order(cls, order_id):
        order = cls.query.get(order_id)
        if order:
            order.status = "deleted"
            order.updated_at = func.now()
            return order
        return None

    @classmethod
    def get_order(cls, order_id):
        return cls.query.get(order_id)

    @classmethod
    def get_orders(cls):
        return cls.query.all()

    @classmethod
    def get_orders_by_user(cls, user_id):
        return cls.query.filter_by(user_id=user_id).all()

    @classmethod
    def get_orders_by_product(cls, product_id):
        return cls.query.filter_by(product_id=product_id).all()

    @classmethod
    def get_orders_by_status(cls, status):
        return cls.query.filter_by(status=status).all()