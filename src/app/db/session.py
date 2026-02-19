from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from ..config import DATABASE_URL

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class OrderService:
    def __init__(self, db):
        self.db = db

    def create_order(self, order_data):
        # Assuming order_data contains all necessary fields
        # Perform stock validation here
        if not self.check_stock(order_data):
            raise ValueError("Insufficient stock")

        # Create order in the database
        order = Order(**order_data)
        self.db.add(order)
        self.db.commit()
        return order

    def check_stock(self, order_data):
        # Implement logic to check stock
        # This could involve querying a database or external service
        # For simplicity, let's assume stock is always available
        return True

class Order:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)