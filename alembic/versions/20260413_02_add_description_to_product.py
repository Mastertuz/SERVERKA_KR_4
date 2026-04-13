"""add description to product

Revision ID: 20260413_02
Revises: 20260413_01
Create Date: 2026-04-13 00:00:01
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "20260413_02"
down_revision: Union[str, Sequence[str], None] = "20260413_01"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        "product",
        sa.Column(
            "description",
            sa.String(length=500),
            nullable=True,
            server_default="No description",
        ),
    )
    op.execute("UPDATE product SET description = 'Autofilled description' WHERE description IS NULL")
    op.alter_column(
        "product",
        "description",
        existing_type=sa.String(length=500),
        nullable=False,
        server_default=None,
    )


def downgrade() -> None:
    op.drop_column("product", "description")

