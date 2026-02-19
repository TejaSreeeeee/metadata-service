from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.core.database import SessionLocal
from app.schemas.search import SearchResponse
from app.services.search_service import search_service


router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/search", response_model=List[SearchResponse])
def search(query: str, db: Session = Depends(get_db)):
    return search_service(query, db)
