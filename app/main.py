from fastapi import FastAPI
from app.core.database import Base, engine

# Import models so SQLAlchemy registers tables
import app.models.dataset
import app.models.column
import app.models.lineage

# Import routers
from app.api.dataset import router as dataset_router
from app.api.lineage import router as lineage_router
from app.api.search import router as search_router


# Create all tables in database
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Metadata Management Service",
    description="Service for managing datasets, lineage relationships, and intelligent search with strict priority ordering.",
    version="1.0.0"
)


# Include API routers
app.include_router(dataset_router, tags=["Datasets"])
app.include_router(lineage_router, tags=["Lineage"])
app.include_router(search_router, tags=["Search"])


@app.get("/", tags=["Health"])
def root():
    """
    Health check endpoint to verify service is running.
    """
    return {"message": "Metadata Service Running"}
