from fastapi import FastAPI

app = FastAPI()

products = []

@app.post("/products")
def create_product(product: dict):
    products.append(product)
    return product

@app.get("/products")
def list_products():
    return products