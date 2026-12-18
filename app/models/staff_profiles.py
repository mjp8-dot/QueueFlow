from datetime import datetime, timezone
from uuid import uuid4, UUID

from sqlmodel import SQLModel, Field
from sqlalchemy import Column, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID


class StaffProfiles(SQLModel, table=True):

    __tablename__ = "staff_profiles"

    id: UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )

    user_id: UUID = Field(
        foreign_key="users.id",
        unique=True,
        nullable=False,
    )

    is_available: bool = Field(default=True, nullable=False)

    max_daily_appointments: int = Field(
        default=10,
        gt=0,
        nullable=False,
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_type=DateTime(timezone=True),
        nullable=False,
        sa_column_kwargs={
            "onupdate": lambda: datetime.now(timezone.utc)
        },
    )