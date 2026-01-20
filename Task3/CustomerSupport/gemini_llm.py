import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_response(order_id, status):
    prompt = f"""
    A customer asked about order #{order_id}.
    Order status: {status}.
    Respond politely and clearly.
    """
    response = model.generate_content(prompt)
    return response.text.strip()
