# Allows administrators to invite staff members without exposing staff registration publicly.

from datetime import datetime, timezone
from pydantic import EmailStr
from sqlalchemy import DateTime
from sqlmodel import SQLModel, Field
from uuid import uuid4, UUID
from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID

from app.models.enums import Role


class StaffInvitation(SQLModel, table=True):

    __tablename__ = "staff_invitations"

    id : UUID = Field(
        sa_column=Column(
            PGUUID(as_uuid=True),
            primary_key=True,
            default=uuid4
        )
    )
    email : EmailStr = Field(..., unique=True)
    token_hash : str = Field(..., nullable=False)

    expires_at: datetime = Field(
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    invited_by : UUID = Field(foreign_key="users.id", nullable=False)
    