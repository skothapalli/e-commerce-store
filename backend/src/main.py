from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, products, orders

app = FastAPI()

# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(orders.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the E-commerce Store API"}