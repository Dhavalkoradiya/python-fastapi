# listed proparty return at api response
from pydantic import BaseModel

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    isDone: bool
    priority: int