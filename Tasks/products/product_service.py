import requests

PRODUCT_API = "https://dummyjson.com/products"

def fetch_products():
    response = requests.get(PRODUCT_API)
    return response.json()["products"]
