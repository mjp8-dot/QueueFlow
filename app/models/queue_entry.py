from typing import TYPE_CHECKING, Optional
from datetime import date, datetime, timezone
from sqlalchemy import DateTime
from pydantic.v1 import EmailStr
from sqlmodel import Relationship, SQLModel, Field
from uuid import uuid4, UUID
from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID

from app.models.enums import Role, AppointmentStatus, QueueStatus

if TYPE_CHECKING:
    from app.models.users import User
    from app.models.services import Services
    from app.models.staff_profiles import StaffProfiles
    from app.models.appointment_events import AppointmentEvent
    
class QueueEntry(SQLModel, table=True):

    __tablename__ = "queue_entries"

    id : UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )
    customer_id : UUID = Field(foreign_key="users.id", nullable=False)
    staff_id : UUID = Field(foreign_key="staff_profiles.id", nullable=False)
    service_id : UUID = Field(foreign_key="services.id", nullable=False)

    queue_entry_date: date = Field(
        default_factory=lambda: datetime.now(timezone.utc).date(),
        nullable=False,
        index=True,
    )

    token_number : int = Field(..., nullable=False)
    status: QueueStatus = Field(
        default=QueueStatus.WAITING,
        nullable=False,
    )

    joined_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    called_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
    )

    started_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
    )

    completed_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),
    )

    # relationships

    customer: "User" = Relationship(
        back_populates="queue_entries",
        sa_relationship_kwargs={"lazy": "selectin"}
    )

    service : "Services" = Relationship(
        back_populates="queue_entries",
        sa_relationship_kwargs={"lazy": "selectin"}
    )

    staff_profiles : "StaffProfiles" = Relationship(
        back_populates="queue_entries",
        sa_relationship_kwargs={"lazy": "selectin"}
    )

    appointment_events : list["AppointmentEvent"] = Relationship(
        back_populates="queue_entry",
        sa_relationship_kwargs={"lazy": "selectin"}
    )