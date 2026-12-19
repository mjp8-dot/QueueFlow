# Implements a many-to-many relationship between StaffProfile and Service.
# A staff member can provide multiple services, and a service can be provided by multiple staff members.

from datetime import datetime, timezone
from pydantic.v1 import EmailStr
from sqlmodel import SQLModel, Field
from uuid import uuid4, UUID
from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID

from app.models.enums import Role

class StaffServices(SQLModel, table=True):

    __tablename__ = "staff_services"

    staff_id: UUID = Field(
        primary_key=True,
        foreign_key="staff_profiles.id",
        nullable=False,
    )

    service_id: UUID = Field(
        primary_key=True,
        foreign_key="services.id",
        nullable=False,
    )