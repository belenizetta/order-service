from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Define the base class for the database models
Base = declarative_base()

# Define the Order model
class Order(Base):
    __tablename__ = 'orders'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    status = Column(String, nullable=True)

    user = relationship("User", back_populates="orders")
    product = relationship("Product", back_populates="orders")

# Define the User model
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    orders = relationship("Order", back_populates="user")

# Define the Product model
class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)

# Create the database engine
engine = create_engine('postgresql://username:password@localhost:5432/mydatabase')

# Create the session
Session = sessionmaker(bind=engine)
session = Session()

# Example usage
new_order = Order(user_id=1, product_id=1, quantity=2, price=19.99)
session.add(new_order)
session.commit()

# Close the session
session.close()