from utils.gemini import generate_with_fallback

def simplify_document(text: str) -> str:
    if not text or not text.strip():
        return "No text provided for simplification."

    prompt = f"""
You are an Indian Legal Assistant.

Rewrite the following legal document in very simple English.

Rules:
- Do not change the legal meaning.
- Use short and easy sentences.
- Explain difficult legal terms where necessary.
- Keep the response well organized.

Document:

{text}
"""

    return generate_with_fallback(prompt)