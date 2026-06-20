from fastapi import FastAPI
from auth import router as auth_router
from folder_crud import router as folder_router
from todo_crud import router as todo_router
from user import router as user_router
app=FastAPI()

app.include_router(auth_router)
app.include_router(folder_router)
app.include_router(todo_router)
app.include_router(user_router)