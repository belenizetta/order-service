import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.app.main import app
from src.app.services import user_client as uc
from src.app.db.session import get_db
from src.app.models.models import Base

class DummyClient:
    async def get_user(self, user_id: int):
        class U:
            def model_dump(self):
                return {"id": user_id, "name": "X", "email": "x@example.com", "status": "active"}
        return U()

engine = create_engine("sqlite+pysqlite:///:memory:", future=True)
Base.metadata.create_all(engine)
TestingSessionLocal = sessionmaker(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
uc._client_instance = DummyClient()

@pytest.fixture
def client():
    return TestClient(app)

def test_create_order_endpoint(client):
    resp = client.post("/orders", json={"user_id":1, "product_id":10, "quantity":2, "price":5.0})
    assert resp.status_code == 201
    data = resp.json()
    assert data["product_id"] == 10

def test_get_order_endpoint(client):
    created = client.post("/orders", json={"user_id":1, "product_id":10, "quantity":2, "price":5.0}).json()
    resp = client.get(f"/orders/{created['id']}")
    assert resp.status_code == 200

def test_list_orders_endpoint(client):
    client.post("/orders", json={"user_id":1, "product_id":10, "quantity":2, "price":5.0})
    resp = client.get("/orders")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)

def test_update_order_endpoint(client):
    created = client.post("/orders", json={"user_id":1, "product_id":10, "quantity":2, "price":5.0}).json()
    resp = client.put(f"/orders/{created['id']}", json={"quantity":3})
    assert resp.status_code == 200
    assert resp.json()["quantity"] == 3

def test_delete_order_endpoint(client):
    created = client.post("/orders", json={"user_id":1, "product_id":10, "quantity":2, "price":5.0}).json()
    resp = client.delete(f"/orders/{created['id']}")
    assert resp.status_code == 204
