from fastapi import APIRouter, status, HTTPException
from models.User import User
from response_model.UserResponse import UserResponse
from database.db import SessionDependency
from request_model.UserRequest import UserRequest
from sqlmodel import select
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Encode user password
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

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


@router.post("/login", )
async def login():
    pass