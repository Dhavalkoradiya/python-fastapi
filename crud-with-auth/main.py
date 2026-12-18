from contextlib import asynccontextmanager
from fastapi import FastAPI
from database.db import create_table
from routers.todo import router as todo_router
from routers.auth import router as auth_router
from routers.user import router as user_router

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

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(todo_router)
