from datetime import datetime, timezone
from sqlmodel import Field
from models.TodoBase import TodoBase

class Todo(TodoBase, table=True):
    id: int | None = Field(primary_key=True, default=None)
    user_id: int | None = Field(foreign_key="user.id")
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False
    )