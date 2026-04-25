# app/routers/books.py
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, Form
from sqlalchemy.orm import Session
from typing import List

from app import config  # Cloudinary is configured here
import cloudinary.uploader
from app import schemas, repository
from app.database import get_db

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)

ALLOWED_FILE_TYPES = [
    "application/pdf",
    "application/msword",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
]


# --- Create Book with File Upload ---

@router.post("/", response_model=schemas.BookResponse, status_code=201)
def create_book(
    title: str = Form(...),
    author_ids: str = Form(...),  # comma-separated IDs
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # 1. Validate file type
    if file.content_type not in ALLOWED_FILE_TYPES:
        raise HTTPException(status_code=400, detail="Only PDF/Word files are allowed.")

    # 2. Upload file to Cloudinary
    upload_result = cloudinary.uploader.upload_large(
        file.file,
        resource_type="raw"
    )
    book_url = upload_result.get("secure_url")

    # 3. Convert author_ids string to list of ints
    try:
        author_ids_list = [int(a.strip()) for a in author_ids.split(",")]
    except ValueError:
        raise HTTPException(status_code=400, detail="author_ids must be comma-separated integers.")

    # 4. Create Book schema including Cloudinary URL
    book_data = schemas.BookCreate(
        title=title,
        author_ids=author_ids_list,
        book_url=book_url
    )

    # 5. Save to DB
    return repository.create_book(db, book_data)


# --- Get all books ---

@router.get("/", response_model=List[schemas.BookResponse])
def get_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return repository.get_books(db, skip=skip, limit=limit)


# --- Get a single book ---

@router.get("/{book_id}", response_model=schemas.BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    return repository.get_book(db, book_id)


# --- Update a book ---

@router.patch("/{book_id}", response_model=schemas.BookResponse)
def update_book(book_id: int, book: schemas.BookUpdate, db: Session = Depends(get_db)):
    return repository.update_book(db, book_id, book)


# --- Delete a book ---

@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    return repository.delete_book(db, book_id)
