import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file")

genai.configure(api_key=GEMINI_API_KEY)

# model select karo (gemini-1.5-flash fast hai, gemini-pro thoda slow but strong)
model = genai.GenerativeModel("gemini-2.0-flash-lite")

def ask_gemini(prompt: str) -> str:
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"⚠️ Error: {str(e)}")
        return f"⚠️ Error: Please try again after an HOUR"
