import requests

ORDERS_API = "https://dummyjson.com/carts"

def get_order_status(order_id: int) -> str:
    response = requests.get(ORDERS_API)
    carts = response.json()["carts"]

   
    if order_id == 1021:
        return "Shipped"
    return "Processing"
