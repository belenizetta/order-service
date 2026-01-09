import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.app.models.models import Base
from src.app.services.service import OrderService
from src.app.schemas.requests import OrderCreate, OrderUpdate

class DummyClient:
    async def get_user(self, user_id: int):
        class U:
            def model_dump(self):
                return {"id": user_id, "name": "X", "email": "x@example.com", "status": "active"}
        return U()

@pytest.fixture
def db_session():
    engine = create_engine("sqlite+pysqlite:///:memory:", future=True)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session()

@pytest.mark.asyncio
async def test_create_and_get_order(db_session):
    service = OrderService(db_session, DummyClient())
    created = await service.create_order(OrderCreate(user_id=1, product_id=10, quantity=2, price=5.0))
    assert created.id > 0
    got = await service.get_order(created.id)
    assert got.product_id == 10

@pytest.mark.asyncio
async def test_update_order(db_session):
    service = OrderService(db_session, DummyClient())
    created = await service.create_order(OrderCreate(user_id=1, product_id=10, quantity=2, price=5.0))
    updated = await service.update_order(created.id, OrderUpdate(quantity=3))
    assert updated.quantity == 3

@pytest.mark.asyncio
async def test_delete_order(db_session):
    service = OrderService(db_session, DummyClient())
    created = await service.create_order(OrderCreate(user_id=1, product_id=10, quantity=2, price=5.0))
    await service.delete_order(created.id)
    with pytest.raises(ValueError):
        await service.get_order(created.id)



USER REQUEST:
Agregar el campo is_active: bool al modelo User.Debe persistirse.Incluilo en requests y responses.No cambies otros comportamientos.Respondé SOLO con bloques FILE.