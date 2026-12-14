"""add mobile to users

Revision ID: a8800c2b2afd
Revises: bdaf6445a6a2
Create Date: 2026-12-14 22:51:39.406683

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a8800c2b2afd'
down_revision: Union[str, Sequence[str], None] = 'bdaf6445a6a2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("users", sa.Column("mobile", sa.String(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("users", "mobile")
