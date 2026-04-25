from sqlalchemy.orm import Session
from fastapi import HTTPException

from app import models, schemas


# ───────────────────────── AUTHORS ─────────────────────────

def get_authors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Author).offset(skip).limit(limit).all()


def get_author(db: Session, author_id: int):
    author = db.query(models.Author).filter(models.Author.id == author_id).first()
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    return author


def create_author(db: Session, author: schemas.AuthorCreate):
    existing = db.query(models.Author).filter(models.Author.name == author.name).first()
    if existing:
        raise HTTPException(status_code=400, detail=f"Author '{author.name}' already exists.")
    db_author = models.Author(
        name=author.name,
        birth_year=author.birth_year,
        nationality=author.nationality,
    )
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author


def update_author(db: Session, author_id: int, author_update: schemas.AuthorUpdate):
    db_author = get_author(db, author_id)
    update_data = author_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_author, field, value)
    db.commit()
    db.refresh(db_author)
    return db_author


def delete_author(db: Session, author_id: int):
    db_author = get_author(db, author_id)
    db.delete(db_author)
    db.commit()
    return {"detail": f"Author '{db_author.name}' deleted successfully"}


# ───────────────────────── BOOKS ─────────────────────────

def get_books(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Book).offset(skip).limit(limit).all()


def get_book(db: Session, book_id: int):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


def create_book(db: Session, book: schemas.BookCreate):
    existing = db.query(models.Book).filter(models.Book.title == book.title).first()
    if existing:
        raise HTTPException(status_code=400, detail=f"Book '{book.title}' already exists.")

    book_url_str = str(book.book_url) if book.book_url else None
    db_book = models.Book(title=book.title, book_url=book_url_str)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    # Attach authors
    for author_id in book.author_ids:
        author = db.query(models.Author).filter(models.Author.id == author_id).first()
        if not author:
            raise HTTPException(status_code=404, detail=f"Author with id {author_id} not found")
        db_book.authors.append(author)

    db.commit()
    db.refresh(db_book)
    return db_book


def update_book(db: Session, book_id: int, book_update: schemas.BookUpdate):
    db_book = get_book(db, book_id)
    update_data = book_update.model_dump(exclude_unset=True)

    # Handle author_ids separately
    author_ids = update_data.pop("author_ids", None)
    if author_ids is not None:
        db_book.authors.clear()
        for author_id in author_ids:
            author = db.query(models.Author).filter(models.Author.id == author_id).first()
            if not author:
                raise HTTPException(status_code=404, detail=f"Author with id {author_id} not found")
            db_book.authors.append(author)

    for field, value in update_data.items():
        setattr(db_book, field, value)

    db.commit()
    db.refresh(db_book)
    return db_book


def delete_book(db: Session, book_id: int):
    db_book = get_book(db, book_id)
    db.delete(db_book)
    db.commit()
    return {"detail": f"Book '{db_book.title}' deleted successfully"}
