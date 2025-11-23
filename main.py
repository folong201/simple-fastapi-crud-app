import os
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
from mongoengine import connect, DoesNotExist
from models import Product
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/crud-db")
DB_NAME = os.getenv("MONGO_DB", None)

# Connect to MongoDB via MongoEngine
# If MONGO_URI contains the DB name, you can omit db=DB_NAME
if DB_NAME:
    connect(host=MONGO_URI, db=DB_NAME)
else:
    connect(host=MONGO_URI)

app = FastAPI(title="Produit CRUD - FastAPI + MongoEngine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic schemas
class ProductIn(BaseModel):
    name: str = Field(..., example="Café moulu")
    description: Optional[str] = Field(None, example="Mélange 250g")
    price: float = Field(..., example=12.5)
    in_stock: Optional[int] = Field(0, example=10)

class ProductUpdate(BaseModel):
    name: Optional[str]
    description: Optional[str]
    price: Optional[float]
    in_stock: Optional[int]

class ProductOut(BaseModel):
    id: str
    name: str
    description: Optional[str]
    price: float
    in_stock: int

    class Config:
        orm_mode = True

# Helpers
def product_to_out(p: Product) -> ProductOut:
    return ProductOut(
        id=str(p.id),
        name=p.name,
        description=p.description,
        price=p.price,
        in_stock=p.in_stock or 0,
    )

# Routes
@app.post("/products", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductIn):
    p = Product(
        name=payload.name,
        description=payload.description,
        price=payload.price,
        in_stock=payload.in_stock or 0,
    )
    p.save()
    return product_to_out(p)

@app.get("/products", response_model=List[ProductOut])
def list_products():
    products = Product.objects()
    return [product_to_out(p) for p in products]

@app.get("/products/{product_id}", response_model=ProductOut)
def get_product(product_id: str):
    try:
        p = Product.objects.get(id=product_id)
        return product_to_out(p)
    except DoesNotExist:
        raise HTTPException(status_code=404, detail="Produit non trouvé")

@app.put("/products/{product_id}", response_model=ProductOut)
def update_product(product_id: str, payload: ProductUpdate):
    try:
        p = Product.objects.get(id=product_id)
    except DoesNotExist:
        raise HTTPException(status_code=404, detail="Produit non trouvé")

    update_data = {k: v for k, v in payload.dict().items() if v is not None}
    if update_data:
        p.update(**update_data)
        # refresh from db
        p.reload()
    return product_to_out(p)

@app.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: str):
    try:
        p = Product.objects.get(id=product_id)
    except DoesNotExist:
        raise HTTPException(status_code=404, detail="Produit non trouvé")

    p.delete()
    return None