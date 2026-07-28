# app/routers/user_router.py

from fastapi import APIRouter
from app.schemas.user import UserCreate,UserUpdate,UserResponse,UserDelete
from app.services.user_service import UserService
router = APIRouter()

@router.post("/users")
async def create_user(user: UserCreate):
    return await UserService.create_user(user)

@router.patch("/users/:id")
async def update_user(user: UserUpdate):
    return await UserService.update_user(user)

@router.get("/users",response_model=list[UserResponse])
async def get_user():
    return await UserService.get_user()

@router.delete("/users/:id")
async def delete_user(user: UserDelete):
    return await UserService.delete_user(user)