# To handle the request proparty, add validation, swagger schema defination
from typing import Optional
from pydantic import BaseModel,Field


class TodoRequest(BaseModel):
    id: Optional[int] = Field(ge=1, description="During todo creation, id is not required", default=None)
    title: str = Field(min_length=2, max_length=10)
    description: str = Field(min_length=2, max_length=50)
    isDone: Optional[bool] = Field(default=False, )
    priority: int = Field(le=5, ge=1)

    model_config = {
        "json_schema_extra" : {
            "example" : {
                "title" : "Todo title",
                "description" : "Todo description",
                "isDone" : False,
                "priority" : 1
            }
        }
    }