
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from app.routes import router as task_router
from fastapi import FastAPI
from app.services.recovery import recover_interrupted_tasks
from app.core.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    print("RepoGuardian AI database initialized!")

    recover_interrupted_tasks()

    yield


app = FastAPI(
    title="RepoGuardian AI",
    description="Autonomous AI-powered repository monitoring and code quality system",
    version="0.1.0",
    lifespan=lifespan
)
app.include_router(task_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to RepoGuardian AI",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "RepoGuardian AI",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
