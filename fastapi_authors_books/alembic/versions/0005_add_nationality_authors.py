"""add_nationality_authors

Revision ID: 2fce593994ad
Revises: a7560f71786b
Create Date: 2026-01-20 14:45:59.539427

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0005_add_nationality_authors'
down_revision: Union[str, Sequence[str], None] = '0004_add_birth_year_authors'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('authors', sa.Column('nationality', sa.String(length=100), nullable=True))


def downgrade() -> None:
    op.drop_column('authors', 'nationality')

