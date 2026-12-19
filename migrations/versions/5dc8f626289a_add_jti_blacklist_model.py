"""Repair the JTI blacklist table if revision 3ae was stamped without it.

Revision ID: 5dc8f626289a
Revises: 3ae48ef446c9
Create Date: 2026-12-19 22:43:09.149345
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5dc8f626289a'
down_revision: Union[str, Sequence[str], None] = '3ae48ef446c9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create the missing table without failing if revision 3ae created it."""
    op.execute(
        sa.text(
            """
            CREATE TABLE IF NOT EXISTS jti_blacklist (
                jti VARCHAR NOT NULL,
                created_at TIMESTAMP WITH TIME ZONE NOT NULL,
                PRIMARY KEY (jti)
            )
            """
        )
    )


def downgrade() -> None:
    """Leave the table for revision 3ae to remove."""
    pass
