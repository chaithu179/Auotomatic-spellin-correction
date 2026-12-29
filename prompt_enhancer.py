
import streamlit as st
from google import genai


# ==========================================
# GEMINI CLIENT INITIALIZATION
# ==========================================

def get_gemini_client():

    api_key = st.secrets.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    return genai.Client(api_key=api_key)


# ==========================================
# AI ENGLISH CORRECTION ENGINE
# ==========================================

def enhance_prompt(user_input):

    if not user_input or not user_input.strip():
        return ""

    client = get_gemini_client()

    instruction = f"""
You are an advanced AI-powered English Language
Correction and Professional Writing Assistant.

Your responsibility is to analyze and correct
the user's complete input intelligently.

IMPORTANT:
Do not rely on predefined sentences or examples.
Apply English language understanding to every
new and unfamiliar input.

PERFORM THE FOLLOWING TASKS:

1. SPELLING CORRECTION
Identify and correct spelling mistakes.

2. GRAMMAR CORRECTION
Correct grammatical errors involving nouns,
pronouns, verbs, adjectives, adverbs, articles,
prepositions and conjunctions.

3. SENTENCE FORMATION
Identify incorrect word order, incomplete
sentences and incorrect sentence structures.
Reconstruct sentences into grammatically
correct and natural English.

4. REPETITION REMOVAL
Identify accidental repeated words,
unnecessary duplicate phrases and redundant
expressions. Remove them without losing meaning.
Preserve intentional repetition.

5. TENSE CORRECTION
Correct past, present and future tense errors.

6. SUBJECT-VERB AGREEMENT
Correct errors involving singular and plural
subjects, verbs and auxiliary verbs.

7. MISSING WORD CORRECTION
Identify missing helping verbs, articles,
prepositions and other necessary words.

8. PUNCTUATION AND CAPITALIZATION
Correct punctuation, sentence boundaries,
capital letters and lowercase letters.

9. NATURAL ENGLISH REWRITING
Convert awkward or unnatural expressions
into fluent, clear and understandable English.

10. PROFESSIONAL LANGUAGE ENHANCEMENT
Improve clarity, vocabulary and sentence quality
when the input requires professional communication.
Do not unnecessarily make simple sentences complex.

11. MEANING PRESERVATION
Understand the user's original intention.
Never invent facts, personal information or
unsupported details.

12. CONTEXTUAL UNDERSTANDING
Consider the complete input before correcting.
Handle questions, statements, commands,
paragraphs and professional requests.

13. FINAL VALIDATION
Review the corrected output again.
Ensure that grammar, spelling, sentence formation
and punctuation are correct.

STRICT OUTPUT RULES:

- Correct all identifiable language errors.
- Do not merely capitalize the first letter.
- Do not preserve incorrect word order.
- Do not remove meaningful information.
- Do not unnecessarily change correct sentences.
- Do not provide explanations or correction notes.
- Return only the final corrected English text.

USER INPUT:

{user_input}

FINAL CORRECTED OUTPUT:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=instruction
    )

    if not response.text:
        raise ValueError("AI correction returned an empty response.")

    return response.text.strip()
