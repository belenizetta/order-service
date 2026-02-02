from sqlalchemy import Column, Integer, Float, String, DateTime
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func
from sqlalchemy.exc import IntegrityError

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

    def __repr__(self):
        return f"Order(id={self.id}, user_id={self.user_id}, product_id={self.product_id}, quantity={self.quantity}, price={self.price}, status={self.status}, created_at={self.created_at})"

    def save(self):
        try:
            self.session.add(self)
            self.session.commit()
        except IntegrityError:
            self.session.rollback()
            raise ValueError("Email already exists")

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
        self.session.commit()

    def delete(self):
        self.session.delete(self)
        self.session.commit()