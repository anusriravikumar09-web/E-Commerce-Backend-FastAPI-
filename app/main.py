from typing import Dict, List, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="E-Commerce Backend", version="1.0.0")


class Product(BaseModel):
    id: int
    name: str
    price: float
    category: str


class ProductCreate(BaseModel):
    name: str
    price: float
    category: str


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None


products_db: List[Product] = [
    Product(id=1, name="Laptop", price=999.99, category="Electronics"),
    Product(id=2, name="Headphones", price=79.99, category="Audio"),
]


@app.get("/health")
def health_check() -> Dict[str, str]:
    return {"status": "ok"}


@app.get("/products", response_model=List[Product])
def list_products() -> List[Product]:
    return products_db


@app.post("/products", response_model=Product, status_code=201)
def create_product(product: ProductCreate) -> Product:
    new_product = Product(
        id=len(products_db) + 1,
        name=product.name,
        price=product.price,
        category=product.category,
    )
    products_db.append(new_product)
    return new_product


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int) -> Product:
    for product in products_db:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")


@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, product_update: ProductUpdate) -> Product:
    for product in products_db:
        if product.id == product_id:
            if product_update.name is not None:
                product.name = product_update.name
            if product_update.price is not None:
                product.price = product_update.price
            if product_update.category is not None:
                product.category = product_update.category
            return product
    raise HTTPException(status_code=404, detail="Product not found")


@app.delete("/products/{product_id}")
def delete_product(product_id: int) -> Dict[str, str]:
    for index, product in enumerate(products_db):
        if product.id == product_id:
            products_db.pop(index)
            return {"detail": "Product deleted"}
    raise HTTPException(status_code=404, detail="Product not found")
