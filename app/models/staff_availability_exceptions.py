# Purpose: Records periods when staff members are unavailable despite having a normal working schedule.
from typing import TYPE_CHECKING
from datetime import datetime, timezone
from datetime import datetime, timezone, time

from pydantic import EmailStr
from sqlmodel import SQLModel, Field, Relationship
from uuid import uuid4, UUID
from sqlalchemy import Column, DateTime, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID

from app.models.enums import Role

if TYPE_CHECKING:
    from app.models.staff_profiles import StaffProfiles

class StaffAvailabilityExceptions(SQLModel, table=True):

    __tablename__ = "staff_availability_exceptions"

    id: UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )

    staff_id: UUID = Field(foreign_key="staff_profiles.id", nullable=False)

    start_time: time = Field(
        nullable=False,
    )

    end_time: time = Field(
        nullable=False,
    )

    reason: str = Field(
        nullable=True,
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False,
    )  

    #relationships

    staff_profiles : "StaffProfiles" = Relationship(
        back_populates="staff_availability_exceptions",
        sa_relationship_kwargs={"lazy": "selectin"}
    )