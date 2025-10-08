from fastapi import FastAPI
from models import product


app = FastAPI()

@app.get("/")
def greet():
    return "Welcome to Telusko Trac"

products = [
    product(1, "phone", "budget phone", 99, 10 ),
    product(1, "laptop", "gaming laptop", 999, 6 ),
    product(1, "Tab", "big mobile", 90, 7 )
]

@app.get("/products")
def get_all_products():
    return "all products"