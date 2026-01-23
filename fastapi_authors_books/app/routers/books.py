# app/routers/books.py
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException,Form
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

@router.post("/", response_model=schemas.Book)
def create_book(
    title: str = Form(...),
    author_ids: str = Form(...),  # comma-separated IDs
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # 1️⃣ Validate file type
    if file.content_type not in ALLOWED_FILE_TYPES:
        raise HTTPException(status_code=400, detail="Only PDF/Word files are allowed.")

    # 2️⃣ Upload file to Cloudinary
    upload_result = cloudinary.uploader.upload_large(
        file.file,
        resource_type="raw"
    )
    book_url = upload_result.get("secure_url")

    # 3️⃣ Convert author_ids string to list of ints
    author_ids_list = [int(a) for a in author_ids.split(",")]

    # 4️⃣ Create Book schema including Cloudinary URL
    book_data = schemas.BookCreate(
        title=title,
        author_ids=author_ids_list,
        book_url=book_url
    )

    # 5️⃣ Call repository to save to DB
    return repository.create_book(db, book_data)
# --- Get all books ---
@router.get("/", response_model=List[schemas.Book])
def get_books(db: Session = Depends(get_db)):
    return repository.get_books(db)

# --- Get a single book ---
@router.get("/{book_id}", response_model=schemas.Book)
def get_book(book_id: int, db: Session = Depends(get_db)):
    return repository.get_book(db, book_id)
