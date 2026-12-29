
import streamlit as st
from google import genai


# ==========================================
# GEMINI CLIENT
# ==========================================

def get_gemini_client():

    api_key = st.secrets.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    return genai.Client(api_key=api_key)


# ==========================================
# AI PROMPT ENHANCEMENT
# ==========================================

def enhance_prompt(user_input):

    if not user_input or not user_input.strip():
        return ""

    client = get_gemini_client()

    instruction = f"""
You are an expert Prompt Engineering Assistant.

Convert the user's simple or unclear request into a
professional, clear, detailed and structured prompt.

Follow these rules:

1. Preserve the user's original intention.
2. Correct spelling and grammar mistakes.
3. Identify the main topic and task.
4. Add relevant context and useful instructions.
5. Make the prompt specific and actionable.
6. Use clear and professional English.
7. Include suitable output requirements.
8. Do not invent personal details or unsupported facts.
9. Do not answer the user's request.
10. Return only the enhanced prompt.

USER INPUT:
{user_input}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=instruction
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text.strip()

