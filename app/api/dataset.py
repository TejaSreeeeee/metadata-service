from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.schemas.dataset import DatasetResponse, DatasetCreate
from app.core.database import SessionLocal
from app.services.dataset_service import (
    create_dataset_service,
    get_dataset_with_lineage_service
)

router = APIRouter(
    prefix="/datasets",
    tags=["Datasets"]
)

# Dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CREATE DATASET

@router.post(
    "",
    response_model=DatasetResponse,
    status_code=status.HTTP_201_CREATED
)
def create_dataset(dataset: DatasetCreate, db: Session = Depends(get_db)):
    created_dataset = create_dataset_service(dataset, db)

    # Return full dataset including lineage
    return get_dataset_with_lineage_service(created_dataset.fqn, db)


# GET DATASET WITH LINEAGE

@router.get(
    "/{fqn}",
    response_model=DatasetResponse,
    status_code=status.HTTP_200_OK
)
def get_dataset(fqn: str, db: Session = Depends(get_db)):
    return get_dataset_with_lineage_service(fqn, db)
