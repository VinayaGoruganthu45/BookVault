"""create authors table

Revision ID: 0001_create_authors
Revises:
Create Date: 2026-01-20 12:00:00

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers
revision = '0001_create_authors'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'authors',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(length=255), unique=True, nullable=False)
    )

def downgrade():
    op.drop_table('authors')
