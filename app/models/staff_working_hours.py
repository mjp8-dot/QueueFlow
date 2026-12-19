# Defines the working schedule of individual staff members.

from datetime import datetime, timezone
from datetime import datetime, timezone, time
from pydantic.v1 import EmailStr
from sqlmodel import SQLModel, Field, Relationship
from uuid import uuid4, UUID
from sqlalchemy import Column, DateTime, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID

from app.models.enums import Role

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.staff_profiles import StaffProfiles

class StaffWorkingHours(SQLModel, table=True):

    __tablename__ = "staff_working_hours"

    id: UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )

    staff_id: UUID = Field(foreign_key="staff_profiles.id", nullable=False)

    day_of_week: int = Field(..., ge=0, le=6)  # 0=Monday, 6=Sunday

    start_time: time = Field(
        nullable=False,
    )

    end_time: time = Field(
        nullable=False,
    )

    starts_at: datetime = Field(
        sa_type=DateTime(timezone=True),
        nullable=False,
    )   

    ends_at: datetime = Field(
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    #relationships

    staff_profiles : "StaffProfiles" = Relationship(
        back_populates="staff_working_hours",
        sa_relationship_kwargs={"lazy": "selectin"}
    )