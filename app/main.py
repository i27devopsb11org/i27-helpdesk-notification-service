from fastapi import FastAPI
from dotenv import load_dotenv
import os

# Load .env ONLY for local dev
load_dotenv(".env")
load_dotenv(".env.local", override=True)

from app.routes.notification_routes import router as notification_router

# DB: import the models so they register their tables with Base
from app.db.base import engine, Base
from app.models.notifications import Notification
from app.models.notification_log import NotificationLog

app = FastAPI(title="Notification Service")


@app.on_event("startup")
def create_tables():
    # Create any missing tables from the models (like Spring's ddl-auto: update)
    Base.metadata.create_all(bind=engine)
    print("Tables ready")

@app.get("/healthz")
def health():
    return {"status": "UP"}

@app.get("/readyz")
def ready():
    return {"status": "READY"}

app.include_router(notification_router)
