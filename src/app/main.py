from fastapi import FastAPI
from .api.router import router
from .services.user_client import user_client_lifespan

app = FastAPI(title="order-service", version="1.0.0")

app.router.lifespan_context = user_client_lifespan

app.include_router(router)

