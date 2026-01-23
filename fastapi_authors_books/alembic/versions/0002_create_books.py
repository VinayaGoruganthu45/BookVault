"""create books table

Revision ID: 0002_create_books
Revises: 0001_create_authors
Create Date: 2026-01-20 12:05:00

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers
revision = '0002_create_books'
down_revision = '0001_create_authors'
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'books',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('title', sa.String(length=255), unique=True, nullable=False)
    )

def downgrade():
    op.drop_table('books')
