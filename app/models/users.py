from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from app.models.appointments import Appointments
    from app.models.staff_profiles import StaffProfiles
    from app.models.queue_entry import QueueEntry
    from app.models.appointment_events import AppointmentEvent
    from app.models.staff_invitations import StaffInvitations
    
from datetime import datetime, timezone
from uuid import uuid4, UUID

from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import Column, DateTime, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID

from app.models.enums import Role


class User(SQLModel, table=True):

    __tablename__ = "users"

    id: UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )

    full_name: str = Field(..., min_length=1, max_length=100)

    email: str = Field(
        sa_type=String(320),
        unique=True,
        nullable=False,
    )

    hashed_password: str = Field(..., nullable=False)

    role: Role = Field(default=Role.CUSTOMER, nullable=False)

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

    appointments : list["Appointments"] = Relationship(
        back_populates="customer",
        sa_relationship_kwargs={"lazy": "selectin"}
        )

    staff_profile : Optional["StaffProfiles"] = Relationship(
        back_populates="user",
        sa_relationship_kwargs={"lazy": "selectin"}
        )

    queue_entries: list["QueueEntry"] = Relationship(
        back_populates="customer",
        sa_relationship_kwargs={"lazy": "selectin"}
        )

    appointment_events: list["AppointmentEvent"] = Relationship(
        back_populates="customer",
        sa_relationship_kwargs={"lazy": "selectin"}
        )

    staff_invitations: list["StaffInvitations"] = Relationship(
        back_populates="invited_by",
        sa_relationship_kwargs={"lazy": "selectin"}
    )