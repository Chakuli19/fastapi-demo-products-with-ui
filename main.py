from fastapi import FastAPI
from models import product

app = FastAPI()

@app.get("/")
def greet():
    return "Welcome to Telusko Trac"

products = [
    product(id=1, name="phone", description="budget phone", price=99, quantity=10),
    product(id=2, name="laptop", description="gaming laptop", price=999, quantity=6),
    product(id=3, name="pen", description="write", price=90, quantity=7),
    product(id=4, name="table", description="wooden", price=80, quantity=1),
]

@app.get("/products")
def get_all_products():
    return products


@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
        
    return "product not found"

@app.post("/product")
def add_product(product: product):
    products.append(product)
    return product


@app.put("/product")
def update_product(id: int, product: product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "added successfully"
    return "error"

@app.delete("/product")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "deleted successfully"
            
    return "not found"