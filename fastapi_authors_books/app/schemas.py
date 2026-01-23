from pydantic import BaseModel
from typing import List, Optional

# Nested schema for Book inside Author
class BookInfo(BaseModel):
    id: int
    title: str

    class Config:
        orm_mode = True

# Nested schema for Author inside Book
class AuthorInfo(BaseModel):
    id: int
    name: str
    birth_year: Optional[int] = None
    nationality: Optional[str] = None  # <-- add nationality

    class Config:
        orm_mode = True

# Schemas for Author
class AuthorBase(BaseModel):
    name: str
    birth_year: Optional[int] = None
    nationality: Optional[str] = None  # <-- add nationality

class AuthorCreate(AuthorBase):
    pass

class Author(AuthorBase):
    id: int
    books: List[BookInfo] = []  # actual book details
    book_count: int = 0

    class Config:
        orm_mode = True

# Schemas for Book
class BookBase(BaseModel):
    title: str

class BookCreate(BookBase):
    author_ids: List[int]

class Book(BookBase):
    id: int
    authors: List[AuthorInfo] = []  # actual author details
    author_count: int = 0

    class Config:
        orm_mode = True
