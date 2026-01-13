from sqlalchemy.orm import Session
import logging
from sqlalchemy import select
from ..models.models import Order, User
from ..schemas.requests import OrderCreate, OrderUpdate
from ..schemas.responses import OrderRead, User
from .user_client import UserServiceClient, UserNotFound, UserServiceError, UserInvalidResponse

class OrderService:
    def __init__(self, db: Session, user_client: UserServiceClient):
        self.db = db
        self.user_client = user_client
        self.logger = logging.getLogger("order-service")

    async def create_order(self, payload: OrderCreate) -> OrderRead:
        try:
            user = await self.user_client.get_user(payload.user_id)
        except UserNotFound:
            raise ValueError("Usuario no existe")
        except UserInvalidResponse:
            raise RuntimeError("Contrato inválido del user-service")
        except UserServiceError as e:
            raise RuntimeError(str(e))
        order = Order(user_id=payload.user_id, product_id=payload.product_id, quantity=payload.quantity, price=payload.price)
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        self.logger.info({"event":"order_created","order_id":order.id,"user_id":order.user_id})
        return OrderRead(id=order.id, user_id=order.user_id, product_id=order.product_id, quantity=order.quantity, price=order.price, status=order.status, user=User(**user.model_dump()))

    async def get_order(self, order_id: int, include_user: bool = False) -> OrderRead:
        stmt = select(Order).where(Order.id == order_id)
        order = self.db.execute(stmt).scalar_one_or_none()
        if order is None:
            raise ValueError("Orden no encontrada")
        user = None
        if include_user:
            try:
                u = await self.user_client.get_user(order.user_id)
                user = User(**u.model_dump())
            except Exception:
                user = None
        self.logger.info({"event":"order_fetched","order_id":order.id,"include_user":include_user})
        return OrderRead(id=order.id, user_id=order.user_id, product_id=order.product_id, quantity=order.quantity, price=order.price, status=order.status, user=user)

    async def list_orders(self) -> list[OrderRead]:
        stmt = select(Order)
        rows = self.db.execute(stmt).scalars().all()
        return [OrderRead(id=o.id, user_id=o.user_id, product_id=o.product_id, quantity=o.quantity, price=o.price, status=o.status, user=None) for o in rows]

    async def update_order(self, order_id: int, payload: OrderUpdate) -> OrderRead:
        stmt = select(Order).where(Order.id == order_id)
        order = self.db.execute(stmt).scalar_one_or_none()
        if order is None:
            raise ValueError("Orden no encontrada")
        try:
            _ = await self.user_client.get_user(order.user_id)
        except UserNotFound:
            raise ValueError("Usuario no existe")
        except UserInvalidResponse:
            raise RuntimeError("Contrato inválido del user-service")
        except UserServiceError as e:
            raise RuntimeError(str(e))
        if payload.product_id is not None:
            order.product_id = payload.product_id
        if payload.quantity is not None:
            order.quantity = payload.quantity
        if payload.price is not None:
            order.price = payload.price
        if payload.status is not None:
            order.status = payload.status
        self.db.commit()
        self.db.refresh(order)
        self.logger.info({"event":"order_updated","order_id":order.id})
        return OrderRead(id=order.id, user_id=order.user_id, product_id=order.product_id, quantity=order.quantity, price=order.price, status=order.status, user=None)

    async def delete_order(self, order_id: int) -> None:
        stmt = select(Order).where(Order.id == order_id)
        order = self.db.execute(stmt).scalar_one_or_none()
        if order is None:
            return None
        self.db.delete(order)
        self.db.commit()
        self.logger.info({"event":"order_deleted","order_id":order_id})

    async def count_users(self) -> int:
        stmt = select(func.count(User.id))
        return (await self.db.execute(stmt)).scalar_one_or_none()