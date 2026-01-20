import os
import requests
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()


def fetch_products_from_api():
    """Fetches the list of products from the DummyJSON API."""
    url = "https://dummyjson.com/products"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json().get("products", [])
    except Exception as e:
        return {"error": f"Failed to fetch products: {str(e)}"}
    return []


api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)
MODEL_ID = "gemini-2.0-flash"

def product_recommendation_agent(user_query):
 
    tools = [fetch_products_from_api]
    
    system_instruction = (
        "You are a Product Recommendation Agent. Follow these steps:\n"
        "1. CALL the fetch_products_from_api tool to get live data.\n"
        "2. Note: The API prices are in USD. Use 1 USD = 83 INR for conversion.\n"
        "3. Filter products by the user's budget and category (e.g., smartphones).\n"
        "4. Select the best match based on preferences like 'camera' or 'battery'.\n"
        "5. Output ONLY a valid JSON object."
    )

    chat = client.chats.create(
        model=MODEL_ID,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            tools=tools,
            response_mime_type="application/json"
        )
    )

    response = chat.send_message(user_query)
    
    
    return response.text


if __name__ == "__main__":
    print("--- Product Recommendation Agent ---")
    user_input = "I want a smartphone under ₹15,000 with a good camera."
    
    try:
        print(f"User Request: {user_input} Processing...")
        result = product_recommendation_agent(user_input)
        
   
        json_result = json.loads(result)
        print("Recommended Product:")
        print(json.dumps(json_result, indent=2))
        
    except Exception as e:
        print(f"Agent Error: {e}")