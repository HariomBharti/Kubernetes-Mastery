
from dotenv import load_dotenv

# Load environment variables before importing database configuration
load_dotenv()

from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine

app = FastAPI(
    title="Kubernetes Mastery API",
    description="Backend API for the Kubernetes Mastery application.",
    version="0.1.0",
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "application": "Kubernetes Mastery",
        "service": "backend",
        "status": "running",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
    }


@app.get("/health/database")
def database_health_check() -> dict[str, str]:
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "database": "connected",
    }

