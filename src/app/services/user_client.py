DATABASE_URL = 'postgresql+psycopg://postgres:postgres@localhost:5432/app_db'
import asyncio
import httpx
from typing import Optional
from ..config import USER_SERVICE_BASE_URL, HTTP_TIMEOUT_SECONDS, HTTP_MAX_RETRIES
from ..schemas.responses import User

class UserServiceError(Exception):
    pass

class UserNotFound(Exception):
    pass

class UserInvalidResponse(Exception):
    pass

class UserServiceClient:
    def __init__(self, base_url: str, timeout_seconds: float, max_retries: int):
        self.base_url = base_url
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self._client: Optional[httpx.AsyncClient] = None

    def client(self) -> httpx.AsyncClient:
        if self._client is None:
            self._client = httpx.AsyncClient(base_url=self.base_url, timeout=self.timeout_seconds)
        return self._client

    async def close(self):
        if self._client is not None:
            await self._client.aclose()
            self._client = None

    async def get_user(self, user_id: int) -> User:
        attempt = 0
        delay = 0.2
        while True:
            try:
                resp = await self.client().get(f"/users/{user_id}")
                if resp.status_code == 404:
                    raise UserNotFound("Usuario no encontrado")
                resp.raise_for_status()
                data = resp.json()
                try:
                    user = User.model_validate(data)
                except Exception:
                    raise UserInvalidResponse("Respuesta inválida del user-service")
                return user
            except httpx.ReadTimeout:
                attempt += 1
                if attempt > self.max_retries:
                    raise UserServiceError("Timeout comunicando con user-service")
                await asyncio.sleep(delay)
                delay = min(delay * 2, 2.0)
            except httpx.HTTPStatusError as e:
                raise UserServiceError(f"Error {e.response.status_code} en user-service")
            except httpx.HTTPError:
                attempt += 1
                if attempt > self.max_retries:
                    raise UserServiceError("Error de red con user-service")
                await asyncio.sleep(delay)
                delay = min(delay * 2, 2.0)

_client_instance = UserServiceClient(USER_SERVICE_BASE_URL, HTTP_TIMEOUT_SECONDS, HTTP_MAX_RETRIES)

def get_user_client() -> UserServiceClient:
    return _client_instance

async def user_client_lifespan(app):
    yield
    await _client_instance.close()

