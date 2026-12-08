from contextlib import asynccontextmanager
from fastapi import FastAPI, status
from models.Todo import Todo
from database.db import create_table, SessionDependency
from request_model.TodoRequest import TodoRequest
from response_model.TodoResponse import TodoResponse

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
async def create_todo(todoReq: TodoRequest, session: SessionDependency):
    todo = Todo.model_validate(todoReq)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

