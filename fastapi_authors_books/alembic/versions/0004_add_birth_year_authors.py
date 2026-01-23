"""add birth_year column to authors

Revision ID: 0004_add_birth_year_authors
Revises: 0003_create_author_book
Create Date: 2026-01-20 12:15:00

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers
revision = '0004_add_birth_year_authors'
down_revision = '0003_create_author_book'
branch_labels = None
depends_on = None

def upgrade():
    op.add_column('authors', sa.Column('birth_year', sa.Integer, nullable=True))

def downgrade():
    op.drop_column('authors', 'birth_year')
