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
        return OrderRead(id=order.id, user_id=order.user_id, product_id=order.product_id, quantity=order.quantity, price=order.price, status=order.status, user=User(**user.model_dump