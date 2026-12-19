from datetime import datetime, timezone
from uuid import uuid4, UUID
from typing import TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import Column, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID

from app.models.enums import ResignationStatus

if TYPE_CHECKING:
    from app.models.staff_profiles import StaffProfiles

class ResignationRequests(SQLModel, table=True):

    __tablename__ = "resignation_requests"

    id: UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )

    staff_id: UUID = Field(foreign_key="staff_profiles.id", nullable=False)

    reason: str = Field(
        min_length=1,
        max_length=1000,
        nullable=False,
    )

    status: ResignationStatus = Field(
        default=ResignationStatus.PENDING,
        nullable=False,
    )

    reviewed_by: UUID | None = Field(
        default=None,
        foreign_key="staff_profiles.id",
    )

    reviewed_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    #relationships

    staff_profiles: "StaffProfiles" = Relationship(
        back_populates="resignation_requests",
        sa_relationship_kwargs={
            "lazy": "selectin",
            "foreign_keys": "[ResignationRequests.staff_id]"
        }
    )