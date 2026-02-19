from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.lineage import LineageCreate
from app.models.lineage import Lineage
from app.models.dataset import Dataset
from app.utils.graph import has_cycle

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/lineage")
def add_lineage(lineage: LineageCreate, db: Session = Depends(get_db)):

    # Check both datasets exist
    source = db.query(Dataset).filter(Dataset.fqn == lineage.source_fqn).first()
    target = db.query(Dataset).filter(Dataset.fqn == lineage.target_fqn).first()

    if not source or not target:
        raise HTTPException(status_code=404, detail="Dataset not found")

    # Build current graph
    edges = db.query(Lineage).all()
    graph = {}

    for edge in edges:
        graph.setdefault(edge.source_fqn, []).append(edge.target_fqn)

    # Add new edge temporarily
    graph.setdefault(lineage.source_fqn, []).append(lineage.target_fqn)

    # Check for cycle
    if has_cycle(graph):
        raise HTTPException(status_code=400, detail="Cycle detected!")

    # Save lineage
    new_lineage = Lineage(
        source_fqn=lineage.source_fqn,
        target_fqn=lineage.target_fqn
    )

    db.add(new_lineage)
    db.commit()

    return {"message": "Lineage added successfully"}
