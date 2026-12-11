from pydantic import BaseModel,Field,field_validator
from fastapi import FastAPI
from database.db import create_product,read_products,update_product,delet_product

class Product(BaseModel):
    name: str = Field(min_length=2)
    description: str = Field(min_length=1)
    price: float = Field(gt=0)
    quantity:int = Field(gt=-1)
    category:str = Field(min_length=1)

app = FastAPI()

@app.post("/products")
def add_products(product:Product):
    new_id = create_product(product.name,product.description,product.price,product.quantity,product.category)
    return f"product added succesffully, product id: {new_id}"

@app.get("/products")
def read_all_products():
    products =  read_products()
    return products if products else []

@app.get("/products/{product_id}")
def read_product_by_id(product_id:int):
    product = read_products(product_id)
    return product if product else "Product not found"
    
@app.put("/products/{product_id}")
def update_product_serv(product_id:int,field,value):
    if read_products(product_id):
        update_product(product_id,field,value)
        return f"product {product_id} updated succesffully"
    return "Product not found"

@app.delete("/products/{product_id}")
def delete_product_serv(product_id:int):
    if read_products(product_id):
        delet_product(product_id)
        return f"product {product_id} deleted succesffully"
    return "Product not found"
