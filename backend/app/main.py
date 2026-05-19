from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import connect_to_mongo, close_mongo_connection
from app.routes import auth, products, ai, workflow, reports, marketplace


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    print(f"{settings.APP_NAME} v{settings.APP_VERSION} started")
    try:
        yield
    finally:
        await close_mongo_connection()
        print(f"{settings.APP_NAME} shut down")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Agentic AI-based ecommerce product listing assistant for small-scale vendors",
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "message": "Welcome to Listora AI - AI-powered product listing assistant",
    }


# Health check
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


# Include routers
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(ai.router)
app.include_router(workflow.router)
app.include_router(reports.router)
app.include_router(marketplace.router)
