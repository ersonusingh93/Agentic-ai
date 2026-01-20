from fastapi import FastAPI
from intent import detect_intent
from order_service import get_order_status
from gemini_llm import generate_response
from memory import save_interaction

app = FastAPI(title="Customer Support AI Agent")

@app.get("/support")
def customer_support(query: str):
    intent = detect_intent(query)

    if intent == "order_status":
        order_id = int(query.split("#")[-1])
        status = get_order_status(order_id)
        message = generate_response(order_id, status)

        response = {
            "orderId": order_id,
            "status": status,
            "message": message
        }

        save_interaction(query, response)
        return response

    return {"message": "Sorry, I couldn't understand your request."}
