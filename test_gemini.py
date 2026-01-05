import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Get the API key
api_key = os.getenv("GOOGLE_GEMINI_API_KEY")
print("Loaded API key:", api_key)

# Configure Gemini
genai.configure(api_key=api_key)

try:
    # Use the Gemini model
    model = genai.GenerativeModel("gemini-1.5-flash")
    
    # Simple test prompt
    response = model.generate_content("Say hello Gemini!")
    print("Gemini Response:", response.text)
except Exception as e:
    print("Gemini Error:", e)
