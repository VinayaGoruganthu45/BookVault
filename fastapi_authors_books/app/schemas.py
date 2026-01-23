from typing import List, Optional
from pydantic import BaseModel, EmailStr, HttpUrl

# Nested schema for Book inside Author
class BookInfo(BaseModel):
    id: int
    title: str
    book_url: Optional[HttpUrl] = None  # optional Cloudinary URL

    class Config:
        from_attributes = True

# Nested schema for Author inside Book
class AuthorInfo(BaseModel):
    id: int
    name: str
    birth_year: Optional[int] = None
    nationality: Optional[str] = None

    class Config:
        from_attributes = True

# Schemas for Author
class AuthorBase(BaseModel):
    name: str
    birth_year: Optional[int] = None
    nationality: Optional[str] = None

class AuthorCreate(AuthorBase):
    pass

class Author(AuthorBase):
    id: int
    books: List[BookInfo] = []
    book_count: int = 0

    class Config:
        from_attributes = True

# Schemas for Book
class BookBase(BaseModel):
    title: str

class BookCreate(BookBase):
    author_ids: List[int]
    book_url: Optional[HttpUrl] = None  # Cloudinary URL

class Book(BookBase):
    id: int
    authors: List[AuthorInfo] = []
    author_count: int = 0
    book_url: Optional[HttpUrl] = None

    class Config:
        orm_mode = True
        from_attributes = True

# Schemas for Users
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None

class UserOut(BaseModel):
    id: int
    email: str
    full_name: Optional[str] = None
    is_verified: bool

    class Config:
        from_attributes = True
