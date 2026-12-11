from typing import Annotated

from fastapi import HTTPException, Path, Query, status, APIRouter, Depends
from sqlmodel import select
from models.Todo import Todo
from database.db import SessionDependency
from request_model.TodoRequest import TodoRequest
from response_model.TodoResponse import TodoResponse
from utility import validate_token
from dependencies import CurrentUser

router = APIRouter(
    prefix="/api",
    tags=["Todo"],
    dependencies=[Depends(validate_token)] # only add if you need to authenticate all route in this file
)


@router.post('/todos', response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
async def create_todo(todoReq: TodoRequest, user: CurrentUser, session: SessionDependency):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")

    todo_data = todoReq.model_dump()
    todo_data["user_id"] = user.get('id')

    todo = Todo.model_validate(todo_data)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

@router.get('/todos', response_model=list[TodoResponse], status_code=status.HTTP_200_OK)
async def get_all(session: SessionDependency, user: CurrentUser):
    if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
    
    query = select(Todo).where(Todo.user_id == user.get('id'))
    return session.exec(query).all()

@router.get('/todos/priority', response_model=list[TodoResponse], status_code=status.HTTP_200_OK)
async def get_by_priority(user: CurrentUser, session: SessionDependency, priority: int = Query(ge=1, le=5)):
    if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
    
    query = select(Todo).where(Todo.priority == priority).where(Todo.user_id == user.get('id'))
    result = session.exec(query).all()
    return result

@router.get('/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
async def get_by_id(user: CurrentUser, session: SessionDependency, id: int = Path(ge=1)):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
        
    query = select(Todo).where(Todo.id == id).where(Todo.user_id == user.get('id'))
    result = session.exec(query).first()
    if not result:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect ID") 
    return result

@router.put('/todos/{id}', response_model=TodoResponse, status_code=status.HTTP_200_OK)
async def update_todo(todoReq: TodoRequest, user: CurrentUser, session: SessionDependency, id: int = Path(ge=1)):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
    
    todo = session.exec(select(Todo).where(Todo.id == id).where(Todo.user_id == user.get('id'))).first()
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
async def delete_todo(user: CurrentUser, session: SessionDependency, id: int = Path(ge=1)):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
    
    todo = session.exec(select(Todo).where(Todo.id == id).where(Todo.user_id == user.get('id'))).first()

    if not todo:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect ID") 

    session.delete(todo)
    session.commit()
    return todo