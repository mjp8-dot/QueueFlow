from datetime import datetime, timezone, time
from uuid import uuid4, UUID

from sqlmodel import SQLModel, Field
from sqlalchemy import Column, DateTime, CheckConstraint, Time
from sqlalchemy.dialects.postgresql import UUID as PGUUID


class OrganizationOperatingHours(SQLModel, table=True):

    __tablename__ = "organization_operating_hours"

    id: UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )

    day_of_week: int = Field(..., ge=0, le=6)

    open_time: time = Field(
        sa_type=Time,
        nullable=False,
    )

    close_time: time = Field(
        sa_type=Time,
        nullable=False,
    )

    is_active: bool = Field(default=True, nullable=False)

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