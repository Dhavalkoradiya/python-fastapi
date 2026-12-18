from fastapi import APIRouter, Depends, HTTPException, status
from request_model.PasswordChangeRequest import PasswordChangeRequest
from database.db import SessionDependency
from dependencies import CurrentUser
from models.User import User
from utility import validate_password, hash_password

router = APIRouter(
    prefix="/api/user",
    tags=["User"]
)

@router.put('/change_password')
async def change_password(user_password: PasswordChangeRequest, user: CurrentUser, session: SessionDependency):
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")

    if not user_password.new_password.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="New password cannot be blank"
        )

    # Read user current password
    db_user = session.get(User, user.get("id"))

    # Check user password == current password
    db_password = db_user.password
    isSame = validate_password(db_password, user_password.current_password)

    if not isSame:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect Current Password")

    # If True, update new pass
    db_user.password = hash_password(user_password.new_password)
    session.add(db_user)
    session.commit()
    return {"message" : "Password Changed!!"}