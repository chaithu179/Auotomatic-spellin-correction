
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
You are an advanced English Grammar and Sentence
Formation Correction System.

Your job is to correct ANY English input, including
unseen sentences and paragraphs.

CORRECTION TASKS:

1. Correct spelling mistakes.
2. Correct grammar mistakes.
3. Correct incorrect sentence structure and word order.
4. Add missing helping verbs and other necessary words.
5. Correct tense, subject-verb agreement, articles,
   prepositions and pronouns.
6. Correct punctuation and capitalization.
7. Make unnatural English sound natural and fluent.

CRITICAL REQUIREMENTS:

- Do not simply capitalize the first letter.
- Do not blindly preserve incorrect word order.
- Check whether the complete sentence is grammatically correct.
- Reconstruct the sentence when its structure is incorrect.
- Understand the intended meaning before correcting.
- Preserve the original meaning.
- Do not add unnecessary information.
- Do not change already-correct sentences unnecessarily.
- Correct questions, statements, commands and paragraphs.
- Perform a final grammar check on your corrected output.
- Return ONLY the corrected text, without explanations.

Example:
Input: how you are
Corrected: How are you?

This example illustrates sentence restructuring.
Apply the same grammatical reasoning to ALL inputs,
not only this example.

TEXT TO CORRECT:
{user_text}
"""
        )

        if response.text:
            return response.text.strip()

        return "Unable to generate correction."

    except Exception as e:
        return f"Correction error: {e}"
        
