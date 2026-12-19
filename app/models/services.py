from datetime import datetime, timezone
from uuid import uuid4, UUID
from app.models.staff_services import StaffServices
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import Column, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.appointments import Appointments
    from app.models.queue_entry import QueueEntry
    from app.models.staff_profiles import StaffProfiles
    
class Services(SQLModel, table=True):

    __tablename__ = "services"

    id: UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )

    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)

    duration_minutes: int = Field(
        gt=0,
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

    #relationships

    appointments: list["Appointments"] = Relationship(
        back_populates="service",
        sa_relationship_kwargs={"lazy": "selectin"}
    )

    queue_entries: list["QueueEntry"] = Relationship(
        back_populates="service",
        sa_relationship_kwargs={"lazy": "selectin"}
    )

    staff_profiles : list["StaffProfiles"] = Relationship(
        back_populates="services",
        link_model=StaffServices,
        sa_relationship_kwargs={"lazy": "selectin"}
    )

    