from fastapi import APIRouter

router = APIRouter()

@router.get('/api/auth')
def auth():
    return "auth"