from datetime import datetime, timezone
from sqlmodel import Field
from models.UserBase import UserBase

class User(UserBase, table=True):
    id: int | None = Field(primary_key=True, default=None)
    isActive: bool = Field(default=True)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False
    )