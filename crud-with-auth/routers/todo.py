from fastapi import HTTPException, Path, Query, status, APIRouter
from sqlmodel import select
from models.Todo import Todo
from database.db import SessionDependency
from request_model.TodoRequest import TodoRequest
from response_model.TodoResponse import TodoResponse


router = APIRouter(
    prefix="/api",
    tags=["Todo"]
)

@router.post('/todos', response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
async def create_todo(todoReq: TodoRequest, session: SessionDependency):
    todo = Todo.model_validate(todoReq)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

@router.get('/todos', response_model=list[TodoResponse], status_code=status.HTTP_200_OK)
async def get_all(session: SessionDependency):
    query = select(Todo)
    return session.exec(query).all()

@router.get('/todos/priority', response_model=list[TodoResponse], status_code=status.HTTP_200_OK)
async def get_by_priority(session: SessionDependency, priority: int = Query(ge=1, le=5)):
    query = select(Todo).where(Todo.priority == priority)
    result = session.exec(query).all()
    return result

@router.get('/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
async def get_by_id(session: SessionDependency, id: int = Path(ge=1)):
    todo = session.get(Todo, id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect ID") 
    return todo

@router.put('/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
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

@router.delete('/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
async def delete_todo( session: SessionDependency, id: int = Path(ge=1)):
    todo = session.get(Todo, id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect ID") 

    session.delete(todo)
    session.commit()
    return todo