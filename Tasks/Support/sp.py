import os
import requests
import google.generativeai as genai


genai.configure(api_key="AIzaSyB2QyDC87TSVoodO1k3zkm8jme9olwz0AE")

def get_order_status(order_id: int):
    """Retrieves order status and item list."""
    print(f"\n[System] Accessing Database for Order #{order_id}...")
    
    
    response = requests.get("https://dummyjson.com/carts")
    data = response.json()
    
    if order_id == 1021:
        return {
            "orderId": 1021,
            "status": "Shipped",
            "delivery_days": 2,
            "items": data['carts'][0]['products']
        }
    return {"error": "Order not found."}


SYSTEM_PROMPT = """
You are a helpful customer support agent. 
When providing details about order items, always present them in a clear Markdown table 
with columns for 'Product Name', 'Price', and 'Quantity'. 
Be polite and concise.
"""

tools = [get_order_status]
model = genai.GenerativeModel(
    model_name='gemini-2.0-flash',
    tools=tools,
    system_instruction=SYSTEM_PROMPT
)

chat = model.start_chat(enable_automatic_function_calling=True)

def run_support_agent(user_input):
    print(f"\nUser: {user_input}")
    try:
        response = chat.send_message(user_input)
        print(f"Agent: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run_support_agent("Where is my order #1021 and what did I buy?")