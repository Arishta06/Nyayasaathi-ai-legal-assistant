from utils.gemini import generate_with_fallback

def summarize_document(text: str) -> str:
    if not text or not text.strip():
        return "No text provided for summarization."

    prompt = f"""
You are an Indian Legal Assistant.

Summarize the following legal document.

Provide the summary in this format:

1. Facts
2. Issues
3. Decision
4. Important Legal Points

Use simple English.

Document:

{text}
"""

    return generate_with_fallback(prompt)