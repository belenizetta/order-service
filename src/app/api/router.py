from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from ..schemas.requests import OrderCreate, OrderUpdate
from ..schemas.responses import OrderRead

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
async def create_order(payload: OrderCreate, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    try:
        return await service.create_order(payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.get("/{order_id}", response_model=OrderRead)
async def get_order(order_id: int, include_user: Optional[bool] = False, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    try:
        return await service.get_order(order_id, include_user=include_user)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.get("", response_model=List[OrderRead])
async def list_orders(db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    return await service.list_orders()

@router.put("/{order_id}", response_model=OrderRead)
async def update_order(order_id: int, payload: OrderUpdate, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    try:
        return await service.update_order(order_id, payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order(order_id: int, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    await service.delete_order(order_id)
    return None

# Utility function to validate email
def validate_email(email):
    if not email:
        raise ValueError("Email is required")
    if not "@" in email:
        raise ValueError("Email must contain an '@'")
    if not "." in email:
        raise ValueError("Email must contain a '.'")
    return True

# Update the router to use the utility function
@router.post("", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
async def create_order(payload: OrderCreate, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    if not validate_email(payload.email):
        raise HTTPException(status_code=400, detail="Invalid email")
    try:
        return await service.create_order(payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

@router.put("/{order_id}", response_model=OrderRead, status_code=status.HTTP_200_OK)
async def update_order(order_id: int, payload: OrderUpdate, db=Depends(get_db)):
    client = get_user_client()
    service = OrderService(db, client)
    if not validate_email(payload.email):
        raise HTTPException(status_code=400, detail="Invalid email")
    try:
        return await service.update_order(order_id, payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))