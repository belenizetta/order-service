import asyncio
import psycopg2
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
        self._client: Optional[psycopg2.extensions.Connection] = None

    def client(self) -> psycopg2.extensions.Connection:
        if self._client is None:
            self._client = psycopg2.connect(
                dbname="your_database",
                user="your_username",
                password="your_password",
                host="your_host",
                port="your_port"
            )
        return self._client

    async def close(self):
        if self._client is not None:
            self._client.close()
            self._client = None

    async def get_user(self, user_id: int) -> User:
        attempt = 0
        delay = 0.2
        while True:
            try:
                with self.client() as conn:
                    with conn.cursor() as cur:
                        cur.execute(f"SELECT * FROM users WHERE id = %s", (user_id,))
                        row = cur.fetchone()
                        if row is None:
                            raise UserNotFound("Usuario no encontrado")
                        user = User.model_validate(row)
                return user
            except psycopg2.OperationalError:
                attempt += 1
                if attempt > self.max_retries:
                    raise UserServiceError("Error comunicando con user-service")
                await asyncio.sleep(delay)
                delay = min(delay * 2, 2.0)
            except psycopg2.DatabaseError:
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