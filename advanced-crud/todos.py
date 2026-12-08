from fastapi import FastAPI, Path, Query, HTTPException, status
from TodoModel import Todo
from TodoRequest import TodoRequest
from TodoResponse import TodoResponse
from typing import Annotated

app = FastAPI(
    title="FastAPI Advanced CURD",
    description="REST API for creating, reading, updating, and deleting Todo tasks.",
    version="1.0.0",
)

TODOS = [
    Todo(1, "Project 1", "This is one", False, 1),
    Todo(2, "Project 2", "This is two", False, 2),
    Todo(3, "Project 3", "This is three", False, 2),
    Todo(4, "Project 4", "This is four", False, 2)
]


# READ (All) 
@app.get("/api/todos", response_model=list[TodoResponse], status_code=status.HTTP_200_OK)
async def get_all():
    return TODOS

# READ (Priority)
@app.get("/api/todo/priority", response_model=list[TodoResponse], status_code=status.HTTP_200_OK)
async def get_by_priority(priority: int = Query(ge=1, le=5)): # add query param validation
    priority_result = []
    for i, item in enumerate(TODOS):
        if item.priority == priority:
            priority_result.append(item)
    return priority_result


# CREATE
@app.post("/api/todos", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
async def create_new_todo(todo: TodoRequest):
    """ Convert todo request type into todo model type """
    create_todo = Todo(**todo.model_dump()) # type casting : TodoRequest to TodoModel -> extract dictionary from todo and add into Todo model
    TODOS.append(get_todo_id(create_todo))
    return create_todo


def get_todo_id(todo):
    """create an incremental id"""
    if(len(TODOS) == 0):
        todo.id = 1
    else:
        todo.id = TODOS[-1].id + 1

    return todo


# UPDATE
@app.put('/api/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
async def update_todo(id: Annotated[int, Path(ge=1)], todo: TodoRequest): # Using typing.Annotated avoids default value assignment altogether, letting you keep id first in the function.
    incoming_data = Todo(**todo.model_dump())
    not_found = True
    for i, todo in enumerate(TODOS):
        if todo.id == id:
            if incoming_data.id is None:
                incoming_data.id = todo.id
            TODOS[i] = incoming_data
            not_found = False
            return incoming_data

    if not_found == True:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incorrect id")


# DELETE
@app.delete('/api/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
async def delete_todo(id: int = Path(ge=1)):
    not_found = True
    for i, todo in enumerate(TODOS):
        if todo.id == id:
            not_found = False
            return TODOS.pop(i)

    if not_found == True:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incorrect id")