"""added model relationships

Revision ID: e0dbf86e3c88
Revises: 308e92233fde
Create Date: 2026-12-19 13:32:38.253505
"""
from typing import Sequence, Union

from alembic import op

revision: str = "e0dbf86e3c88"
down_revision: Union[str, Sequence[str], None] = "308e92233fde"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # reviewed_by identifies the staff profile that reviewed the request.
    op.drop_constraint(
        "resignation_requests_reviewed_by_fkey",
        "resignation_requests",
        type_="foreignkey",
    )
    op.create_foreign_key(
        "resignation_requests_reviewed_by_fkey",
        "resignation_requests",
        "staff_profiles",
        ["reviewed_by"],
        ["id"],
    )


def downgrade() -> None:
    op.drop_constraint(
        "resignation_requests_reviewed_by_fkey",
        "resignation_requests",
        type_="foreignkey",
    )
    op.create_foreign_key(
        "resignation_requests_reviewed_by_fkey",
        "resignation_requests",
        "users",
        ["reviewed_by"],
        ["id"],
    )
