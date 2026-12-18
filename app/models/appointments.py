from datetime import datetime, timezone
from uuid import uuid4, UUID

from sqlmodel import SQLModel, Field
from sqlalchemy import Column, DateTime, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID as PGUUID

from app.models.enums import AppointmentStatus


class Appointments(SQLModel, table=True):

    __tablename__ = "appointments"

    id: UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )

    customer_id: UUID = Field(foreign_key="users.id", nullable=False)
    staff_id: UUID = Field(foreign_key="staff_profiles.id", nullable=False)
    service_id: UUID = Field(foreign_key="services.id", nullable=False)

    start_at: datetime = Field(
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    end_at: datetime = Field(
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    status: AppointmentStatus = Field(
        default=AppointmentStatus.BOOKED,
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