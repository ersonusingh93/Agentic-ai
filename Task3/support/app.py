import os
import requests
from google import genai
from google.genai import types

# 1. Setup the Orders API Tool
def get_order_status(order_id: int):
    """
    Fetches the status and details of a specific order.
    Args: order_id: The unique numeric ID of the order.
    """
    # Using the mock endpoint provided: https://dummyjson.com/carts
    # Note: We filter for the specific order logic from the cart data
    response = requests.get("https://dummyjson.com/carts")
    if response.status_status == 200:
        carts = response.json().get("carts", [])
        
        # Simulation logic: In a real app, we'd query by order_id.
        # Here we mock the specific response for #1021 as requested.
        if order_id == 1021:
            return {
                "orderId": 1021,
                "status": "Shipped",
                "message": "Your order has been shipped and will be delivered within 2 days."
            }
        return {"error": "Order not found"}
    return {"error": "API unavailable"}

# 2. Initialize the 2026 Gen AI Client
client = genai.Client(api_key="AIzaSyDImjMa7NZRnfIfEgdbWp-GP3_OOnN0vFQ", http_options={'api_version': 'v1beta'})

# 3. Define the Agent with Instructions & Tools
support_agent = client.agents.create(
    name="SupportPro-2026",
    model="gemini-2.5-flash",
    instructions=(
        "You are a helpful customer support agent. "
        "Use the get_order_status tool whenever a user asks about their order. "
        "Always respond in a polite, human-like tone."
    ),
    tools=[get_order_status]
)

# 4. Handle Interaction with Memory
def handle_query(user_input, session_id=None):
    # The 2026 SDK handles 'Interactions' which automatically manages 
    # tool calling loops and short-term memory.
    interaction = client.interactions.create(
        agent_id=support_agent.id,
        input=user_input,
        interaction_id=session_id  # Short-term memory/Context persistence
    )
    return interaction

# --- Execution Example ---
user_query = "Where is my order #1021?"
result = handle_query(user_query)

# Outputting the structured data for the user
print(result.output_text)