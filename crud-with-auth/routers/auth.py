from fastapi import APIRouter
from models.User import User

router = APIRouter()

@router.get('/api/auth')
def auth():
    return "auth"