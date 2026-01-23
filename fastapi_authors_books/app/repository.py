import cloudinary.uploader
from sqlalchemy.orm import Session
from app import models, schemas
from fastapi import HTTPException

# AUTHORS
def get_authors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Author).offset(skip).limit(limit).all()

def get_author(db: Session, author_id: int):
    return db.query(models.Author).filter(models.Author.id == author_id).first()

def create_author(db: Session, author: schemas.AuthorCreate):
    db_author = models.Author(name=author.name, birth_year=author.birth_year)
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author

# BOOKS
def get_books(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Book).offset(skip).limit(limit).all()

def get_book(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()
def create_book(db: Session, book: schemas.BookCreate):
    # Check duplicate title
    existing = db.query(models.Book).filter(models.Book.title == book.title).first()
    if existing:
        raise HTTPException(status_code=400, detail=f"Book '{book.title}' already exists.")

    book_url_str = str(book.book_url) if book.book_url else None
    db_book = models.Book(title=book.title, book_url=book_url_str)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    for author_id in getattr(book, "author_ids", []):
        author = db.get(models.Author, author_id)
        if author:
            db_book.authors.append(author)
    db.commit()
    return db_book


