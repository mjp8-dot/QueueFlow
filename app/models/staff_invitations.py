"""Allows administrators to invite staff members securely."""
from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from pydantic import EmailStr
from sqlalchemy import Column, DateTime, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.models.users import User


class StaffInvitation(SQLModel, table=True):
    __tablename__ = "staff_invitations"

    id: UUID = Field(
        sa_column=Column(PGUUID(as_uuid=True), primary_key=True, default=uuid4)
    )
    email: EmailStr = Field(sa_type=String(320), unique=True, nullable=False)
    token_hash: str = Field(nullable=False)
    expires_at: datetime = Field(
        sa_type=DateTime(timezone=True),
        nullable=False,
    )

    # Keep the existing PostgreSQL column name while using a distinct Python
    # attribute for the FK, so it cannot collide with the relationship below.
    invited_by_id: UUID = Field(
        sa_column=Column(
            "invited_by",
            PGUUID(as_uuid=True),
            ForeignKey("users.id"),
            nullable=False,
        )
    )

    invited_by: "User" = Relationship(
        back_populates="staff_invitations",
        sa_relationship_kwargs={"lazy": "selectin"},
    )
