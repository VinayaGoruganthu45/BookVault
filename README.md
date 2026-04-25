# 📚 Authors & Books API

A RESTful API for managing authors, books, and users — built with **FastAPI**, **PostgreSQL**, and **SQLAlchemy**.

## Features

- **Full CRUD** for Authors, Books, and Users
- **Many-to-Many** relationship between Authors and Books
- **File uploads** (PDF/Word) to Cloudinary for book files
- **Password hashing** with bcrypt via passlib
- **Async email** notifications using Celery + Redis
- **Database migrations** with Alembic
- **Seed script** to populate sample data

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Task Queue | Celery + Redis |
| File Storage | Cloudinary |
| Auth | passlib (bcrypt) |

## Getting Started

### Prerequisites

- Python 3.12+
- PostgreSQL
- Redis (for Celery)
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

### Installation

```bash
# Clone the repo
git clone https://github.com/your-username/author-book.git
cd author-book

# Install dependencies
uv sync

# Navigate to the app directory
cd fastapi_authors_books

# Copy environment file and fill in your values
cp .env.example .env
```

### Configure `.env`

```env
DATABASE_URL=postgresql+psycopg://postgres:your_password@localhost:5432/author_books
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret
REDIS_URL=redis://localhost:6379/0
```

### Database Setup

```bash
# Create the database
createdb author_books

# Run migrations
alembic upgrade head

# (Optional) Seed sample data
python -m app.seed
```

### Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`  
Interactive docs at `http://localhost:8000/docs`

### Run Celery Worker (for emails)

```bash
celery -A app.celery_app worker --loglevel=info -Q email_queue
```

## API Endpoints

### Authors

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/authors/` | Create an author |
| `GET` | `/authors/` | List all authors |
| `GET` | `/authors/{id}` | Get author by ID |
| `PATCH` | `/authors/{id}` | Update an author |
| `DELETE` | `/authors/{id}` | Delete an author |

### Books

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/books/` | Create a book (with file upload) |
| `GET` | `/books/` | List all books |
| `GET` | `/books/{id}` | Get book by ID |
| `PATCH` | `/books/{id}` | Update a book |
| `DELETE` | `/books/{id}` | Delete a book |

### Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/users/signup` | Register a new user |
| `GET` | `/users/{id}` | Get user by ID |
| `PATCH` | `/users/{id}` | Update user profile |
| `DELETE` | `/users/{id}` | Delete a user |

## Project Structure

```
fastapi_authors_books/
├── app/
│   ├── main.py           # FastAPI app entry point
│   ├── models.py          # SQLAlchemy models
│   ├── schemas.py         # Pydantic schemas
│   ├── database.py        # DB engine & session
│   ├── repository.py      # CRUD operations
│   ├── security.py        # Password hashing (bcrypt)
│   ├── config.py          # Environment config
│   ├── celery_app.py      # Celery configuration
│   ├── tasks.py           # Async email tasks
│   ├── email_utils.py     # Email helper
│   ├── seed.py            # Sample data seeder
│   └── routers/
│       ├── authors.py     # Author endpoints
│       ├── books.py       # Book endpoints
│       └── users.py       # User endpoints
├── alembic/               # Migration files
├── .env.example           # Environment template
└── alembic.ini            # Alembic config
```

## License

This project is open source and available under the [MIT License](LICENSE).
