from fastapi import FastAPI
from app.core.config import APP_NAME
from app.routers.health import router as health_router

app = FastAPI(title=APP_NAME)

app.include_router(health_router)
