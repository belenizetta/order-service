from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from ..db.session import get_db
from ..services.service import OrderService
from ..services.user_client import get_user_client
from ..schemas.requests import OrderCreate, OrderUpdate
from ..schemas.responses import OrderRead

router = APIRouter(prefix="/orders", tags=["orders"])

class StockValidationService:
    def __init__(self, db):
        self.db = db

    async def validate_stock(self, order_id, product_id):
        # Implement stock validation logic here
        # For example, check if the product exists and has enough stock
        pass

@router.post("", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
async def create_order(payload: OrderCreate, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    stock_validation_service = StockValidationService(db)
    
    try:
        await stock_validation_service.validate_stock(payload.order_id, payload.product_id)
        return await service.create_order(payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/{order_id}", response_model=OrderRead)
async def get_order(order_id: int, include_user: Optional[bool] = False, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    stock_validation_service = StockValidationService(db)
    
    try:
        await stock_validation_service.validate_stock(order_id, None)  # Assuming product_id is not provided
        return await service.get_order(order_id, include_user=include_user)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("", response_model=List[OrderRead])
async def list_orders(db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    stock_validation_service = StockValidationService(db)
    
    return await service.list_orders()

@router.put("/{order_id}", response_model=OrderRead)
async def update_order(order_id: int, payload: OrderUpdate, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    stock_validation_service = StockValidationService(db)
    
    try:
        await stock_validation_service.validate_stock(order_id, payload.product_id)
        return await service.update_order(order_id, payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order(order_id: int, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    stock_validation_service = StockValidationService(db)
    
    await stock_validation_service.validate_stock(order_id, None)  # Assuming product_id is not provided
    await service.delete_order(order_id)
    return None