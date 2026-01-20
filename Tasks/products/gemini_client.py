import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel(
    model_name="models/gemini-2.5-pro"
)

def generate_reasoning(prompt: str) -> str:
    response = model.generate_content(prompt)
    return response.text
