from sqlalchemy import Column, Integer, String, Table, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from .database import Base

# Association table for Many-to-Many
author_book = Table(
    "author_book",
    Base.metadata,
    Column("author_id", Integer, ForeignKey("authors.id", ondelete="CASCADE")),
    Column("book_id", Integer, ForeignKey("books.id", ondelete="CASCADE")),
)

class Author(Base):
    __tablename__ = "authors"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    birth_year = Column(Integer, nullable=True)
    nationality = Column(String, nullable=True)
    books = relationship("Book", secondary=author_book, back_populates="authors", lazy="selectin")


class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, unique=True, index=True, nullable=False)
    book_url = Column(String, nullable=True)
    authors = relationship("Author", secondary=author_book, back_populates="books", lazy="selectin")


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    is_verified = Column(Boolean, default=False)