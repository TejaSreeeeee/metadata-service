from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError

from app.models.dataset import Dataset
from app.models.column import ColumnModel
from app.models.lineage import Lineage


# CREATE DATASET

def create_dataset_service(dataset, db: Session):

    # Duplicate check
    existing = db.query(Dataset).filter(Dataset.fqn == dataset.fqn).first()
    if existing:
        raise HTTPException(status_code=400, detail="Dataset already exists")

    parts = dataset.fqn.split(".")

    new_dataset = Dataset(
        fqn=dataset.fqn,
        connection_name=parts[0],
        database_name=parts[1],
        schema_name=parts[2],
        table_name=parts[3],
        source_type=dataset.source_type,
    )

    try:
        db.add(new_dataset)

        for col in dataset.columns:
            column = ColumnModel(
                dataset_fqn=dataset.fqn,
                name=col.name,
                type=col.type,
            )
            db.add(column)

        db.commit()
        db.refresh(new_dataset)

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Database integrity error")

    return new_dataset

# GET DATASET WITH LINEAGE

def get_dataset_with_lineage_service(fqn: str, db: Session):

    dataset = db.query(Dataset).filter(Dataset.fqn == fqn).first()

    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")

    # Use relationship if defined
    columns = dataset.columns

    upstream_edges = db.query(Lineage).filter(
        Lineage.target_fqn == fqn
    ).all()

    downstream_edges = db.query(Lineage).filter(
        Lineage.source_fqn == fqn
    ).all()

    return {
        "fqn": dataset.fqn,
        "source_type": dataset.source_type,
        "columns": columns,
        "upstream": [edge.source_fqn for edge in upstream_edges],
        "downstream": [edge.target_fqn for edge in downstream_edges]
    }
