from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from sqlmodel import select
from database.db import SessionDependency
from models.User import User
from passlib.context import CryptContext
from jose import jwt, JWSError
from dotenv import load_dotenv
import os
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer


load_dotenv()
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ALGO = os.getenv("JWT_ALGO")
oauth2_bearer = OAuth2PasswordBearer(tokenUrl='/api/auth/login')

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Encode user password
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def validate_password(hashed_password: str, password: str) -> bool:
    return pwd_context.verify(hash=hashed_password, secret=password)

async def check_user_cred(email: str, password: str, session: SessionDependency):
    
    # check email first
    db_user = session.exec(select(User).where(User.email == email)).first()
    if not db_user:
        # raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User not registered")
        return False

    # varify password
    valid_password = validate_password(db_user.password, password)
    if not valid_password:
        # raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect Password")
        return False

    return db_user

async def create_jwt_token(data: dict, expiry_time: timedelta):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + expiry_time
    to_encode.update(
        {
            "exp" : expire
        })

    access_token = jwt.encode(claims=to_encode, algorithm=JWT_ALGO, key=JWT_SECRET_KEY)

    return {"access_token" : access_token, "token_type": "bearer"}


def decode_token(token):
    try:
        payload = jwt.decode(token, key=JWT_SECRET_KEY, algorithms=[JWT_ALGO])
        return payload
    except JWSError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")

async def validate_token(token: Annotated[str, Depends(oauth2_bearer)]):
    payload = decode_token(token)
    if payload.get("sub") is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
    return payload