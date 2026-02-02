# src/app/services/order_service.py
from fastapi import HTTPException, status
from fastapi.responses import JSONResponse
from src.app.models.order import Order
from src.app.models.user import User
from src.app.db import get_db
from src.app.services.user_service import get_user_by_id

def validate_stock(order: Order, db):
    user_id = order.user_id
    user = get_user_by_id(user_id, db)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if user.stock < order.quantity:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Insufficient stock")

def create_order(order: Order, db):
    validate_stock(order, db)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

def update_order(order_id: int, order: Order, db):
    validate_stock(order, db)
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    order.name = order.name
    order.email = order.email
    order.status = order.status
    db.commit()
    db.refresh(order)
    return order

def delete_order(order_id: int, db):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    db.delete(order)
    db.commit()
    return order