from sqlalchemy.orm import Session
from . import database
from app import models, repository, schemas


def seed_data():
    db: Session = next(database.get_db())

    # Check if data already exists
    if db.query(models.Author).first() or db.query(models.Book).first():
        print("Database already has data. Skipping seeding.")
        return

    # ----------- CREATE AUTHORS -----------
    authors = [
        repository.create_author(db, schemas.AuthorCreate(name="J.K. Rowling", birth_year=1965, nationality="British")),
        repository.create_author(db, schemas.AuthorCreate(name="George R.R. Martin", birth_year=1948, nationality="American")),
        repository.create_author(db, schemas.AuthorCreate(name="J.R.R. Tolkien", birth_year=1892, nationality="British")),
    ]

    # ----------- CREATE BOOKS -----------
    repository.create_book(db, schemas.BookCreate(title="Harry Potter and the Sorcerer's Stone", author_ids=[authors[0].id]))
    repository.create_book(db, schemas.BookCreate(title="Harry Potter and the Chamber of Secrets", author_ids=[authors[0].id]))
    repository.create_book(db, schemas.BookCreate(title="A Game of Thrones", author_ids=[authors[1].id]))
    repository.create_book(db, schemas.BookCreate(title="The Hobbit", author_ids=[authors[2].id]))
    repository.create_book(db, schemas.BookCreate(title="The Lord of the Rings", author_ids=[authors[2].id]))

    print("Seed data added successfully!")


if __name__ == "__main__":
    seed_data()
