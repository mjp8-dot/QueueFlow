from datetime import datetime, timezone
from uuid import uuid4, UUID
from typing import TYPE_CHECKING

from sqlmodel import SQLModel, Field, Relationship
from app.models.staff_services import StaffServices
from sqlalchemy import Column, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID

if TYPE_CHECKING:
    from app.models.users import User
    from app.models.services import Services
    from app.models.appointments import Appointments
    from app.models.queue_entry import QueueEntry
    from app.models.staff_working_hours import StaffWorkingHours
    from app.models.resignation_requests import ResignationRequests
    from app.models.staff_availability_exceptions import StaffAvailabilityExceptions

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

    # relationships

    user: "User" = Relationship(
        back_populates="staff_profile",
        sa_relationship_kwargs={"lazy": "selectin"}
    )   

    services: list["Services"] = Relationship(
        back_populates="staff_profiles",
        link_model=StaffServices,
        sa_relationship_kwargs={"lazy": "selectin"}
    )   

    appointments : list["Appointments"] = Relationship(
        back_populates="staff_profiles",
        sa_relationship_kwargs={"lazy": "selectin"}
    )

    queue_entries : list["QueueEntry"] = Relationship(
        back_populates="staff_profiles",
        sa_relationship_kwargs={"lazy": "selectin"}
    )

    staff_working_hours : list["StaffWorkingHours"] = Relationship(
        back_populates="staff_profiles",
        sa_relationship_kwargs={"lazy": "selectin"}
    )

    resignation_requests: list["ResignationRequests"] = Relationship(
        back_populates="staff_profiles",
        sa_relationship_kwargs={
            "lazy": "selectin",
            "foreign_keys": "[ResignationRequests.staff_id]"
        }
    )
    staff_availability : list["StaffAvailabilityExceptions"] = Relationship( 
        back_populates="staff_profiles",
        sa_relationship_kwargs={"lazy": "selectin"}
    )