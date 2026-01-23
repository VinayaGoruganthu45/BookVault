"""create author_book association table

Revision ID: 0003_create_author_book
Revises: 0002_create_books
Create Date: 2026-01-20 12:10:00

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers
revision = '0003_create_author_book'
down_revision = '0002_create_books'
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'author_book',
        sa.Column('author_id', sa.Integer, sa.ForeignKey('authors.id'), primary_key=True),
        sa.Column('book_id', sa.Integer, sa.ForeignKey('books.id'), primary_key=True)
    )

def downgrade():
    op.drop_table('author_book')
