import os
import requests
from fastapi import FastAPI
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Gemini Product Agent")


def fetch_smartphones():
    """Fetches a list of smartphones from the product database."""
    url = "https://dummyjson.com/products/category/smartphones"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json().get("products", [])
    return []


client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-2.0-flash" 

@app.get("/recommend")
async def recommend_product(user_query: str):
    sys_instruct = (
        "You are a helpful Product Recommendation Agent. "
        "Use the fetch_smartphones tool to get data. "
        "Filter products based on user budget (convert ₹ to $ at 1:85 ratio). "
        "Recommend the single best product with a reasoning based on camera/specs."
    )


    response = client.models.generate_content(
        model=MODEL_ID,
        config=types.GenerateContentConfig(
            system_instruction=sys_instruct,
            tools=[fetch_smartphones]
        ),
        contents=user_query
    )

    return {
        "user_intent": user_query,
        "agent_response": response.text
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)