from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, status
from sqlmodel import Session
from models.Todo import Todo
from database.db import create_table, get_session
from request_model.TodoRequest import TodoRequest
from response_model.TodoResponse import TodoResponse
from typing import Annotated

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup event
    create_table()

    yield

    # Shutdown event
    pass

app = FastAPI(
    title="FastAPI with RDBMS",
    version="0.0.1",
    lifespan=lifespan
)


@app.post('/api/todos', response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
async def create_todo(todoReq: TodoRequest, session: Annotated[Session, Depends(get_session)]):
    todo = Todo.model_validate(todoReq)
    session.add(todo)
    session.commit()
    return todo

