"""Records periods when staff members are unavailable."""
from datetime import datetime, time, timezone
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import Column, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.models.staff_profiles import StaffProfiles


class StaffAvailabilityExceptions(SQLModel, table=True):
    __tablename__ = "staff_availability_exceptions"

    id: UUID = Field(
        sa_column=Column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    )
    staff_id: UUID = Field(foreign_key="staff_profiles.id", nullable=False)

    start_time: time = Field(nullable=False)
    end_time: time = Field(nullable=False)
    reason: str | None = Field(default=None, nullable=True)

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    staff_profiles: "StaffProfiles" = Relationship(
        back_populates="staff_availability",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
