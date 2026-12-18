from datetime import datetime, timezone
from uuid import uuid4, UUID

from sqlmodel import SQLModel, Field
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