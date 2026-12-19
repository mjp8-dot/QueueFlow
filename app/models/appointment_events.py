"""Maintains a historical record of appointment and queue activity."""
from datetime import datetime, timezone
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import Column, DateTime
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.models.users import User
    from app.models.appointments import Appointments
    from app.models.queue_entry import QueueEntry


class AppointmentEvent(SQLModel, table=True):
    __tablename__ = "appointment_events"

    id: UUID = Field(
        sa_column=Column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    )
    appointment_id: UUID = Field(foreign_key="appointments.id", nullable=False)
    queue_entry_id: UUID | None = Field(
        default=None,
        foreign_key="queue_entries.id",
        nullable=True,
    )
    user_id: UUID = Field(foreign_key="users.id", nullable=False)
    service_id: UUID = Field(foreign_key="services.id", nullable=False)

    description: str = Field(min_length=1, max_length=500)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    customer: "User" = Relationship(
        back_populates="appointment_events",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
    appointment: "Appointments" = Relationship(
        back_populates="appointment_events",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
    # The FK is nullable; keep the forward reference as a plain class name.
    queue_entry: "QueueEntry" = Relationship(
        back_populates="appointment_events",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
