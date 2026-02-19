from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.lineage import Lineage
from app.models.dataset import Dataset


def _has_path(current: str, target: str, db: Session, visited: set):
    if current == target:
        return True

    if current in visited:
        return False

    visited.add(current)

    downstream = db.query(Lineage).filter(
        Lineage.source_fqn == current
    ).all()

    for edge in downstream:
        if _has_path(edge.target_fqn, target, db, visited):
            return True

    return False


def add_lineage_service(source_fqn: str, target_fqn: str, db: Session):

    # Check source exists
    source_exists = db.query(Dataset).filter(
        Dataset.fqn == source_fqn
    ).first()

    if not source_exists:
        raise HTTPException(status_code=404, detail="Source dataset not found")

    # Check target exists
    target_exists = db.query(Dataset).filter(
        Dataset.fqn == target_fqn
    ).first()

    if not target_exists:
        raise HTTPException(status_code=404, detail="Target dataset not found")

    # Prevent self loop
    if source_fqn == target_fqn:
        raise HTTPException(status_code=400, detail="Self-loop is not allowed")

    # Prevent duplicate lineage
    existing = db.query(Lineage).filter(
        Lineage.source_fqn == source_fqn,
        Lineage.target_fqn == target_fqn
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Lineage already exists")

    # Prevent cycles
    if _has_path(target_fqn, source_fqn, db, set()):
        raise HTTPException(
            status_code=400,
            detail="Cycle detected. Lineage creation rejected."
        )

    lineage = Lineage(
        source_fqn=source_fqn,
        target_fqn=target_fqn
    )

    db.add(lineage)
    db.commit()

    return {"message": "Lineage added successfully"}
