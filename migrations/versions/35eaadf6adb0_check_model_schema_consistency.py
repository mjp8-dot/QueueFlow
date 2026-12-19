
"""check model schema consistency

Revision ID: 35eaadf6adb0
Revises: e0dbf86e3c88
Create Date: 2026-12-19 16:45:47.511949
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# Revision identifiers, used by Alembic.
revision: str = "35eaadf6adb0"
down_revision: Union[str, Sequence[str], None] = "e0dbf86e3c88"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "staff_invitations",
        sa.Column("invited_by", sa.UUID(), nullable=False),
    )

    op.create_foreign_key(
        "staff_invitations_invited_by_fkey",
        "staff_invitations",
        "users",
        ["invited_by"],
        ["id"],
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        "staff_invitations_invited_by_fkey",
        "staff_invitations",
        type_="foreignkey",
    )

    op.drop_column("staff_invitations", "invited_by")
