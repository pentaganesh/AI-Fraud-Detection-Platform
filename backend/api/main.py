from fastapi import FastAPI

from backend.api.routes.health import router as health_router
from backend.api.routes.screening import router as screening_router

app = FastAPI(
    title="AI Fraud Detection Platform",
    description="Production-grade AI platform for fraud detection and investigation",
    version="0.1.0",
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "Welcome to the AI Fraud Detection Platform!",
        "status": "running",
        "version": "0.1.0",
    }


app.include_router(
    health_router,
    prefix="/api/v1",
)

app.include_router(
    screening_router,
    prefix="/api/v1",
)