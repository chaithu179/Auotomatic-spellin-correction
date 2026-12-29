
import streamlit as st
from google import genai


# INITIALIZE GEMINI CLIENT
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)


def enhance_prompt(user_text):

    if not user_text or not user_text.strip():
        return ""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"""
You are an expert English grammar and sentence correction assistant.

Correct the user's English text by fixing:
1. Spelling mistakes.
2. Grammar mistakes.
3. Incorrect word order.
4. Sentence formation.
5. Missing punctuation and capitalization.

IMPORTANT RULES:
- Understand the intended meaning before correcting.
- Rewrite incorrect sentence structures into natural English.
- Preserve the original meaning.
- Do not add unnecessary information.
- Do not explain the corrections.
- Return only the corrected text.

Examples:
Input: how you are
Output: How are you?

Input: i am go to college
Output: I am going to college.

Input: she do not like coffee
Output: She does not like coffee.

Input: where you going
Output: Where are you going?

Now correct this text:

{user_text}
"""
        )

        corrected_text = response.text.strip()

        return corrected_text

    except Exception as e:
        return f"Correction error: {e}"
