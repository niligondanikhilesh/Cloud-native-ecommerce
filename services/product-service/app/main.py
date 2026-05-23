from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 1000},
    {"id": 2, "name": "Keyboard", "price": 100},
]

@app.get("/")
def home():
    return {"message": "Product Service Running"}

@app.get("/products")
def get_products():
    return products
