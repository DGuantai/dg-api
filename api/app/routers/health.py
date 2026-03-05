from fastapi import APIRouter
from app.core.config import APP_NAME, APP_ENV
from app.db.session import db_can_connect

router = APIRouter()

@router.get("/health")
def health():
    # Liveness: the process is up
    return {"status": "ok", "app": APP_NAME, "env": APP_ENV}

@router.get("/ready")
def ready():
    # Readiness: can we reach the DB?
    if db_can_connect():
        return {"status": "ready"}
    return {"status": "not-ready", "reason": "db_unreachable"}
