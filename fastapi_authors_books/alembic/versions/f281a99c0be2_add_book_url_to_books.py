"""Add book_url to books

Revision ID: f281a99c0be2
Revises: ae796124b500
Create Date: 2026-01-22 13:45:36.988052

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f281a99c0be2'
down_revision: Union[str, Sequence[str], None] = 'ae796124b500'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    op.add_column('books', sa.Column('book_url', sa.String(), nullable=True))


def downgrade() -> None:
    op.drop_column('books', 'book_url')


