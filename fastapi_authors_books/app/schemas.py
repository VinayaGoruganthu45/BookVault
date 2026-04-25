from typing import List, Optional
from pydantic import BaseModel, EmailStr, HttpUrl, field_validator


# --- Nested schemas (used inside response models) ---

class BookInfo(BaseModel):
    id: int
    title: str
    book_url: Optional[str] = None

    class Config:
        from_attributes = True


class AuthorInfo(BaseModel):
    id: int
    name: str
    birth_year: Optional[int] = None
    nationality: Optional[str] = None

    class Config:
        from_attributes = True


# --- Author schemas ---

class AuthorBase(BaseModel):
    name: str
    birth_year: Optional[int] = None
    nationality: Optional[str] = None


class AuthorCreate(AuthorBase):
    pass


class AuthorUpdate(BaseModel):
    """All fields optional for partial updates."""
    name: Optional[str] = None
    birth_year: Optional[int] = None
    nationality: Optional[str] = None


class AuthorResponse(AuthorBase):
    id: int
    books: List[BookInfo] = []
    book_count: int = 0

    @field_validator("book_count", mode="before")
    @classmethod
    def compute_book_count(cls, v, info):
        books = info.data.get("books", [])
        return len(books) if books else 0

    class Config:
        from_attributes = True


# --- Book schemas ---

class BookBase(BaseModel):
    title: str


class BookCreate(BookBase):
    author_ids: List[int]
    book_url: Optional[str] = None


class BookUpdate(BaseModel):
    """All fields optional for partial updates."""
    title: Optional[str] = None
    author_ids: Optional[List[int]] = None
    book_url: Optional[str] = None


class BookResponse(BookBase):
    id: int
    authors: List[AuthorInfo] = []
    author_count: int = 0
    book_url: Optional[str] = None

    @field_validator("author_count", mode="before")
    @classmethod
    def compute_author_count(cls, v, info):
        authors = info.data.get("authors", [])
        return len(authors) if authors else 0

    class Config:
        from_attributes = True


# --- User schemas ---

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None


class UserUpdate(BaseModel):
    """All fields optional for partial updates."""
    full_name: Optional[str] = None
    password: Optional[str] = None


class UserOut(BaseModel):
    id: int
    email: str
    full_name: Optional[str] = None
    is_verified: bool

    class Config:
        from_attributes = True
