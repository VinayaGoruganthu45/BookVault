# app/routers/books.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app import schemas, repository
from app.database import get_db

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)

@router.post("/", response_model=schemas.Book)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return repository.create_book(db, book)

@router.get("/", response_model=List[schemas.Book])
def get_books(db: Session = Depends(get_db)):
    return repository.get_books(db)

@router.get("/{book_id}", response_model=schemas.Book)
def get_book(book_id: int, db: Session = Depends(get_db)):
    return repository.get_book(db, book_id)
