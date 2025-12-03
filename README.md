# order-service

Servicio FastAPI que gestiona Orders y valida usuarios contra `user-service`.

## Requisitos
- Python 3.12+
- PostgreSQL 16+

## Configuración
Variables de entorno principales:
- `DATABASE_URL` (ej: `postgresql+psycopg://postgres:postgres@db:5432/order_service_db`)
- `USER_SERVICE_BASE_URL` (ej: `http://user-service:8000`)
- `HTTP_TIMEOUT_SECONDS`, `HTTP_MAX_RETRIES`

## Ejecutar con Docker
```
docker compose up --build
```
El servicio queda en `http://localhost:8001`. Base de datos en `localhost:5432`.

## Migraciones
```
alembic upgrade head
```

## Desarrollo local
```
pip install -e .[test]
uvicorn app.main:app --app-dir src --reload
```

## Testing
```
pytest
```

## OpenAPI
Archivo `openapi.json` incluido. También disponible en `GET /openapi.json` del servicio.

## Flujo de interacción con user-service
- En `POST /orders` y `PUT /orders/{id}` se consulta `GET http://user-service:8000/users/{user_id}`.
- Si retorna `404`, se aborta con `400`.
- Si hay error de red o timeout, se responde `502`.
- Se valida estructura mínima (`id`, `name`, `email`, `status`).
- Se guarda/modifica la orden solo si el usuario es válido.

## Estructura
Ver directorio `src/app` para módulos (`api`, `services`, `schemas`, `models`, `db`).

