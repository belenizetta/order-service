import pytest
import respx
import httpx
from src.app.services.user_client import UserServiceClient, UserNotFound, UserServiceError, UserInvalidResponse

@pytest.mark.asyncio
async def test_get_user_ok():
    client = UserServiceClient("http://user-service:8000", 1.0, 1)
    with respx.mock(base_url="http://user-service:8000") as mock:
        mock.get("/users/1").respond(200, json={"id":1, "name":"A", "email":"a@example.com", "status":"active"})
        user = await client.get_user(1)
        assert user.id == 1
    await client.close()

@pytest.mark.asyncio
async def test_get_user_404():
    client = UserServiceClient("http://user-service:8000", 1.0, 1)
    with respx.mock(base_url="http://user-service:8000") as mock:
        mock.get("/users/2").respond(404)
        with pytest.raises(UserNotFound):
            await client.get_user(2)
    await client.close()

@pytest.mark.asyncio
async def test_get_user_timeout():
    client = UserServiceClient("http://user-service:8000", 0.01, 1)
    with respx.mock(base_url="http://user-service:8000") as mock:
        mock.get("/users/3").side_effect = httpx.ReadTimeout("timeout")
        with pytest.raises(UserServiceError):
            await client.get_user(3)
    await client.close()

@pytest.mark.asyncio
async def test_get_user_invalid_json():
    client = UserServiceClient("http://user-service:8000", 1.0, 0)
    with respx.mock(base_url="http://user-service:8000") as mock:
        mock.get("/users/4").respond(200, json={"id":"bad"})
        with pytest.raises(UserInvalidResponse):
            await client.get_user(4)
    await client.close()

