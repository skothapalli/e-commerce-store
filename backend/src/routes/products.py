from fastapi import APIRouter
from models.product import Product
from database import database

router = APIRouter()

@router.get("/products")
async def get_products():
    # Logic to fetch products from the database
    return {"products": []}  # Replace with actual data

@router.post("/products")
async def create_product(product: Product):
    # Logic to create a new product
    return {"message": "Product created successfully!"}