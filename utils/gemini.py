import os
import time
from google import genai
from google.genai.errors import APIError
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from your .env file.")

client = genai.Client(api_key=api_key)

# Ordered model priority for fallbacks on 503/high-demand errors
MODEL_PRIORITY = ["gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro"]

def generate_with_fallback(prompt: str) -> str:
    """
    Attempts generation across prioritized models and handles temporary 503 errors.
    """
    if not prompt or not prompt.strip():
        return "Please provide valid text."

    last_error = None

    for model_name in MODEL_PRIORITY:
        # Try each model up to 2 times before falling back
        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt
                )
                if response and response.text:
                    return response.text
            except APIError as e:
                last_error = str(e)
                if "503" in str(e) or "UNAVAILABLE" in str(e):
                    time.sleep(1)  # Brief wait before retrying or switching models
                    continue
                else:
                    break
            except Exception as e:
                last_error = str(e)
                break

    return f"Error communicating with Gemini API: {last_error}"

def ask_gemini(prompt: str) -> str:
    return generate_with_fallback(prompt)