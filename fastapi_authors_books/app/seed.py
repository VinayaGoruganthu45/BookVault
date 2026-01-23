from sqlalchemy.orm import Session
from . import models, database, repository
from app.database import SessionLocal, engine
from app import models, repository

def seed_data():
    db: Session = next(database.get_db())  # get a session

    # Check if data already exists
    if db.query(models.Author).first() or db.query(models.Book).first():
        print("Database already has data. Skipping seeding.")
        return

    # ----------- CREATE AUTHORS -----------
    authors = [
        crud.create_author(db, "J.K. Rowling"),
        crud.create_author(db, "George R.R. Martin"),
        crud.create_author(db, "J.R.R. Tolkien"),
    ]

    # ----------- CREATE BOOKS -----------
    crud.create_book(db, "Harry Potter and the Sorcerer's Stone", author_ids=[authors[0].id])
    crud.create_book(db, "Harry Potter and the Chamber of Secrets", author_ids=[authors[0].id])
    crud.create_book(db, "A Game of Thrones", author_ids=[authors[1].id])
    crud.create_book(db, "The Hobbit", author_ids=[authors[2].id])
    crud.create_book(db, "The Lord of the Rings", author_ids=[authors[2].id])

    print("Seed data added successfully!")

if __name__ == "__main__":
    seed_data()

