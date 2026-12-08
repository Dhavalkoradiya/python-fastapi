# create model to maintain propaties
from datetime import datetime

class Todo:
    id: int
    title: str
    description: str
    isDone: bool
    priority: int
    created_at: datetime

    def __init__(self, id, title, description, isDone, priority):
        self.id = id
        self.title = title
        self.description = description
        self.isDone = isDone
        self.priority = priority
        self.created_at = datetime.now()