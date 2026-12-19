"""add jti blacklist model

Revision ID: 3ae48ef446c9
Revises: 35eaadf6adb0
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "3ae48ef446c9"
down_revision: Union[str, Sequence[str], None] = "35eaadf6adb0"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "jti_blacklist",
        sa.Column("jti", sa.String(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("jti"),
    )


def downgrade() -> None:
    op.drop_table("jti_blacklist")
