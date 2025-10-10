from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from models import product
from database import SessionLocal, engine, get_db
import database_models

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
)

# Create all tables
database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return {"message": "Welcome to Telusko Trac"}

# Default sample products
products = [
    product(id=1, name="phone", description="budget phone", price=99, quantity=10),
    product(id=2, name="laptop", description="gaming laptop", price=999, quantity=6),
    product(id=3, name="pen", description="write", price=90, quantity=7),
    product(id=4, name="table", description="wooden", price=80, quantity=1),
]

# ✅ Initialize DB properly
def init_db():
    db = SessionLocal()
    try:
        count = db.query(database_models.Product).count()
        if count == 0:
            for p in products:
                db.add(database_models.Product(**p.model_dump()))
            db.commit()
    finally:
        db.close()

init_db()

# ✅ Get all products
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

# ✅ Get product by ID
@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}

# ✅ Add new product
@app.post("/products")
def add_product(p: product, db: Session = Depends(get_db)):
    new_product = database_models.Product(**p.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

# ✅ Update existing product (fixed)
@app.put("/products/{id}")
def update_product(id: int, p: product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if not db_product:
        return {"error": "Product not found"}

    db_product.name = p.name
    db_product.description = p.description
    db_product.price = p.price
    db_product.quantity = p.quantity

    db.commit()
    db.refresh(db_product)
    return {"message": "Product updated successfully", "product": db_product}

# ✅ Delete product
@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message": "Deleted successfully"}
    return {"error": "Product not found"}
