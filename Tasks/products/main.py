from fastapi import FastAPI
from agent import recommend_product

app = FastAPI(title="Product Recommendation Agent")

@app.post("/recommend")
def recommend(query: str):
    return recommend_product(query)
