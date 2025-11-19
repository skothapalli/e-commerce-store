from models.user import User
from database import database

async def create_user(user: User):
    # Logic to create user in database
    pass

async def verify_user(username: str, password: str):
    # Logic to verify user credentials
    pass