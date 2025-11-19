from fastapi import APIRouter
from models.order import Order
from database import database

router = APIRouter()

@router.post("/orders")
async def create_order(order: Order):
    # Logic to create an order
    return {"message": "Order created successfully!"}