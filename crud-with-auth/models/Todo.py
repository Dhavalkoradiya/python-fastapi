from datetime import datetime, timezone
from sqlmodel import SQLModel, Field
from models.TodoBase import TodoBase

class Todo(TodoBase, table=True):
    id: int | None = Field(primary_key=True, default=None)
    # title: str = Field(min_length=2,max_length=10, nullable=False) # availble in TodoBase
    # description: str = Field(min_length=5, max_length=50, nullable=True) # availble in TodoBase
    # priority: int = Field(ge=1, le=5, default=1) # availble in TodoBase
    # isDone: bool = Field(default=False) # availble in TodoBase
    # created_at: datetime = Field(default=datetime.now(), nullable=False)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        nullable=False
    )