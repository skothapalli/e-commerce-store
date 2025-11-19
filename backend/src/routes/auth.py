from fastapi import APIRouter
from models.user import User
from database import database

router = APIRouter()

@router.post("/register")
async def register(user: User):
    # registration logic here
    return {"message": "User registered successfully!"}

@router.post("/login")
async def login(user: User):
    # login logic here
    return {"message": "User logged in successfully!"}