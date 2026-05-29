from fastapi import FastAPI
from app.api.routes import router as api_router
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="A Production-Style Production-Free Local RAG API Engine",
    version="1.0.0"
)

# Include the API endpoints under an /api prefix
app.include_router(api_router, prefix="/api")

@app.get("/")
def read_root():
    """Simple health check endpoint."""
    return {"status": "healthy", "project": settings.PROJECT_NAME}