FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml /app/pyproject.toml
RUN pip install --upgrade pip && pip install "uvicorn[standard]" && pip install -e .

COPY src /app/src
COPY alembic.ini /app/alembic.ini
COPY migrations /app/migrations

ENV SERVICE_NAME=order-service
ENV USER_SERVICE_BASE_URL=http://user-service:8000
ENV HTTP_TIMEOUT_SECONDS=5
ENV HTTP_MAX_RETRIES=3
ENV DATABASE_URL=postgresql+psycopg://postgres:postgres@db:5432/order_service_db

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--app-dir", "src"]

