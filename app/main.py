from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import os

from app.core.config import settings
from app.core.database import connect_to_mongo, close_mongo_connection
from app.api import auth, exams, proctoring, admin


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await connect_to_mongo()
    
    # Create evidence directory if it doesn't exist
    os.makedirs(settings.EVIDENCE_STORAGE_PATH, exist_ok=True)
    
    yield
    
    # Shutdown
    await close_mongo_connection()


app = FastAPI(
    title="ProctorAI API",
    description="AI-powered online examination proctoring system",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for evidence
if os.path.exists(settings.EVIDENCE_STORAGE_PATH):
    app.mount("/evidence", StaticFiles(directory=settings.EVIDENCE_STORAGE_PATH), name="evidence")

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(exams.router, prefix="/api/exams", tags=["Exams"])
app.include_router(proctoring.router, prefix="/api/proctoring", tags=["Proctoring"])
app.include_router(admin.router, prefix="/api/admin", tags=["Admin"])


@app.get("/")
async def root():
    return {
        "message": "ProctorAI API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "environment": settings.ENVIRONMENT
    }
