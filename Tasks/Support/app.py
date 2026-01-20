import os
import requests
import google.generativeai as genai


genai.configure(api_key="")


def get_order_status(order_id: int):
    """
    Retrieves the status and details of a customer order from the database.
    Args:
        order_id: The numeric ID of the order.
    """

    response = requests.get("https://dummyjson.com/carts")
    data = response.json()
    
    
    if order_id == 1021:
        return {
            "orderId": 1021,
            "status": "Shipped",
            "message": "Your order has been shipped and will be delivered within 2 days.",
            "items": data['carts'][0]['products']
        }
    else:
        return {"error": "Order not found."}


tools = [get_order_status]
model = genai.GenerativeModel(
    model_name='gemini-2.0-flash',
    tools=tools
)

chat = model.start_chat(enable_automatic_function_calling=True)

def run_support_agent(user_input):
    print(f"User: {user_input}")

    response = chat.send_message(user_input)
    
    print(f"Agent: {response.text}")
    return response


if __name__ == "__main__":
    print("Customer Support Agent Active")
    
  
    run_support_agent("Where is my order #1021?")

    print("Testing Memory")
    run_support_agent("Wait, when did you say it would arrive?")