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


@router.post("/", response_model=schemas.AuthorResponse, status_code=201)
def create_author(author: schemas.AuthorCreate, db: Session = Depends(get_db)):
    return repository.create_author(db, author)


@router.get("/", response_model=List[schemas.AuthorResponse])
def get_authors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return repository.get_authors(db, skip=skip, limit=limit)


@router.get("/{author_id}", response_model=schemas.AuthorResponse)
def get_author(author_id: int, db: Session = Depends(get_db)):
    return repository.get_author(db, author_id)


@router.patch("/{author_id}", response_model=schemas.AuthorResponse)
def update_author(author_id: int, author: schemas.AuthorUpdate, db: Session = Depends(get_db)):
    return repository.update_author(db, author_id, author)


@router.delete("/{author_id}")
def delete_author(author_id: int, db: Session = Depends(get_db)):
    return repository.delete_author(db, author_id)
