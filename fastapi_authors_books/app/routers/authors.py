# app/routers/authors.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app import schemas, repository
from app.database import get_db

router = APIRouter(
    prefix="/authors",
    tags=["Authors"]
)

@router.post("/", response_model=schemas.Author)
def create_author(author: schemas.AuthorCreate, db: Session = Depends(get_db)):
    return repository.create_author(db, author)

@router.get("/", response_model=List[schemas.Author])
def get_authors(db: Session = Depends(get_db)):
    return repository.get_authors(db)

@router.get("/{author_id}", response_model=schemas.Author)
def get_author(author_id: int, db: Session = Depends(get_db)):
    return repository.get_author(db, author_id)
