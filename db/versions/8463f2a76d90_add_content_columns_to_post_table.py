"""add content columns to post table

Revision ID: 8463f2a76d90
Revises: 064a0ce9fc4f
Create Date: 2025-08-13 16:32:52.063323

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8463f2a76d90'
down_revision: Union[str, Sequence[str], None] = '064a0ce9fc4f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("Content", sa.String(), nullable= False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "Content")
    pass
