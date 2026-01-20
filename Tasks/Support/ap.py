import os
import requests
from google import genai
from google.genai import types


client = genai.Client(api_key="AIzaSyB2QyDC87TSVoodO1k3zkm8jme9olwz0AE")

def get_order_status(order_id: int) -> dict:
    """
    Retrieves the status and details of a customer order.
    Args:
        order_id: The numeric ID of the order.
    """
    try:
        response = requests.get("https://dummyjson.com/carts", timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if order_id == 1021:
            return {
                "orderId": 1021,
                "status": "Shipped",
                "message": "Your order has been shipped and will be delivered within 2 days.",
                "items": data['carts'][0]['products']
            }
        return {"error": "Order ID not found in our records."}
        
    except requests.exceptions.RequestException as e:
        return {"error": f"Database connection failed: {str(e)}"}


def run_support_agent():
    print("--- Customer Support Agent Active (2026 SDK) ---")
    
   
    chat = client.chats.create(
        model="gemini-2.0-flash",
        config=types.GenerateContentConfig(
            tools=[get_order_status],
            system_instruction="You are a helpful and polite customer support agent."
        )
    )

    def process_message(prompt):
        try:
            print(f"\nUser: {prompt}")
            response = chat.send_message(prompt)
            
            if response.text:
                print(f"Agent: {response.text}")
            else:
                print("Agent: I'm sorry, I couldn't process that request.")

        except Exception as e:
           
            print(f"Agent (System Error): I encountered an issue: {str(e)}")

    process_message("Where is my order #1021?")
    
    process_message("Wait, when did you say it would arrive?")

if __name__ == "__main__":
    run_support_agent()