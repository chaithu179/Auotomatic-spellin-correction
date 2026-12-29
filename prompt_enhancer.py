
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
You are an advanced English Language Correction System.

Your task is to correct ANY English text provided by the user.
The input can be a word, phrase, sentence, paragraph, or multiple sentences.

Perform the following corrections wherever necessary:

1. Spelling Correction:
   Identify and correct misspelled words.

2. Grammar Correction:
   Correct errors in tense, articles, prepositions,
   subject-verb agreement, pronouns, and other grammar rules.

3. Sentence Formation:
   Correct incorrect word order, missing words,
   incomplete grammatical structures, and unnatural sentence construction.

4. Punctuation and Capitalization:
   Correct punctuation, capitalization, and sentence boundaries.

5. Natural English:
   Rewrite awkward or unnatural expressions into
   clear, natural, grammatically correct English.

IMPORTANT INSTRUCTIONS:

- Understand the intended meaning from the complete context.
- Correct general and unseen inputs, not just familiar examples.
- Do not depend on predefined sentences or fixed correction patterns.
- Preserve the user's original meaning and intention.
- Do not change already-correct sentences unnecessarily.
- Do not invent information or change the intended message.
- Handle questions, statements, commands, and paragraphs.
- If the input is ambiguous, avoid guessing a new meaning.
- Return only the corrected English text.
- Do not provide explanations unless requested.

USER INPUT:
{user_text}

CORRECTED OUTPUT:
"""
        )

        return response.text.strip()

    except Exception as e:
        return f"Correction error: {e}"
