import google.generativeai as genai
import os

genai.configure(api_key="AIzaSyDImjMa7NZRnfIfEgdbWp-GP3_OOnN0vFQ")
model = genai.GenerativeModel('gemini-2.5-flash')
response = model.generate_content("Hello, how are you?")
print(response.text)


# import google.generativeai as genai

# genai.configure(api_key="AIzaSyDImjMa7NZRnfIfEgdbWp-GP3_OOnN0vFQ")

# for m in genai.list_models():
#     if 'generateContent' in m.supported_generation_methods:
#         print(m.name)