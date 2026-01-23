from app import config  # this will load .env
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from .routers import authors, books, users

app = FastAPI(title="Authors & Books API")

app.include_router(authors.router)
app.include_router(books.router)
app.include_router(users.router)
