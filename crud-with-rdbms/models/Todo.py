from datetime import datetime
from sqlmodel import SQLModel, Field

class Todo(SQLModel):
    id: int | None = Field(primary_key=True, default=None)
    title: str = Field(min_length=2,max_length=10, nullable=False)
    description: str = Field(min_length=5, max_length=50, nullable=True)
    priority: int = Field(ge=1, le=5, default=1)
    isDone: bool = Field(default=False)
    created_at: datetime = Field(default=datetime.now(), nullable=False)