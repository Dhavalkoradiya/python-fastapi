from datetime import timedelta
from typing import Annotated
from fastapi import APIRouter, Depends, status, HTTPException
from models.User import User
from response_model.UserResponse import UserResponse
from database.db import SessionDependency
from request_model.UserRequest import UserRequest
from sqlmodel import select
from fastapi.security import OAuth2PasswordRequestForm
from utility import check_user_cred, hash_password, create_jwt_token


router = APIRouter(
    prefix="/api/auth",
    tags=["Auth"]
)

@router.post('/register', status_code=status.HTTP_201_CREATED, response_model=UserResponse)
async def register(userReq: UserRequest, session: SessionDependency):
    user = User.model_validate(userReq)

    # check unique email validation
    existing_email = session.exec(select(User).where(User.email == userReq.email)).first()
    if existing_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already registered")

    user.password = hash_password(userReq.password)

    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@router.post("/login")
async def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDependency):
    email = form_data.username
    password = form_data.password

    authorized_user = await check_user_cred(email, password, session)

    if not authorized_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="incorrect login credentials. please try again")

    # generate JWT token
    token_data = {
        'sub' : authorized_user.email,
        'id' : authorized_user.id,
        'name' : authorized_user.name
    }
    token_dict = await create_jwt_token(token_data, timedelta(minutes=15))
    return token_dict
