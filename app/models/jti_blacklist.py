from sqlmodel import SQLModel, Field
from datetime import datetime, timezone

class JtiBlacklist(SQLModel, table=True):
    __tablename__ = "jti_blacklist"

    jti: str = Field(primary_key=True)

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False
    )
