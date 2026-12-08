from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Path, Query, status
from sqlmodel import select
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

@app.get('/api/todos', response_model=list[TodoResponse], status_code=status.HTTP_200_OK)
async def get_all(session: SessionDependency):
    query = select(Todo)
    return session.exec(query).all()

@app.get('/api/todos/priority', response_model=list[TodoResponse], status_code=status.HTTP_200_OK)
async def get_by_priority(session: SessionDependency, priority: int = Query(ge=1, le=5)):
    query = select(Todo).where(Todo.priority == priority)
    result = session.exec(query).all()
    return result

@app.get('/api/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
async def get_by_id(session: SessionDependency, id: int = Path(ge=1)):
    todo = session.get(Todo, id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect ID") 
    return todo

@app.put('/api/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
async def update_todo(todoReq: TodoRequest, session: SessionDependency, id: int = Path(ge=1)):
    todo = session.get(Todo, id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect ID")

    todo.title = todoReq.title
    todo.description = todoReq.description
    todo.priority = todoReq.priority
    todo.isDone = todoReq.isDone
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

@app.delete('/api/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
async def delete_todo( session: SessionDependency, id: int = Path(ge=1)):
    todo = session.get(Todo, id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect ID") 

    session.delete(todo)
    session.commit()
    return todo