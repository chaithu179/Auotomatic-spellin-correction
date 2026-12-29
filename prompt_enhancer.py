
import streamlit as st
from google import genai


# ==========================================
# GEMINI MODEL CONFIGURATION
# ==========================================

# CUSTOMIZE THIS: Change the model here if required.
GEMINI_MODEL = "gemini-3.5-flash-lite"


# ==========================================
# INITIALIZE GEMINI CLIENT
# ==========================================

def get_gemini_client():

    api_key = st.secrets.get("GEMINI_API_KEY", "")

    if not api_key:
        raise ValueError(
            "Gemini API key is missing. "
            "Please add GEMINI_API_KEY to Streamlit Secrets."
        )

    return genai.Client(api_key=api_key)


# ==========================================
# COMMON GEMINI RESPONSE FUNCTION
# ==========================================

def generate_ai_response(instruction):

    client = get_gemini_client()

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=instruction
    )

    if not response.text or not response.text.strip():
        raise ValueError("Gemini returned an empty response.")

    return response.text.strip()


# ==========================================
# AI-BASED ENGLISH CORRECTION
# ==========================================

def correct_english(user_input):

    if not user_input or not user_input.strip():
        return ""

    instruction = f"""
You are an expert English language correction assistant,
grammar teacher, and natural language processing system.

Your task is to correct the user's English completely.

CORRECTION REQUIREMENTS:

1. Correct spelling mistakes and missing letters.
2. Correct incorrect or missing words when necessary.
3. Correct grammar and sentence structure.
4. Correct incorrect word order.
5. Correct subject-verb agreement.
6. Correct tense and verb forms.
7. Correct articles and prepositions.
8. Correct singular and plural forms.
9. Improve sentence formation and natural fluency.
10. Correct capitalization and punctuation.
11. Convert incomplete or poorly structured sentences
    into natural, meaningful English.
12. Preserve the user's original meaning and intention.
13. Do not add unrelated information.
14. Do not unnecessarily rewrite sentences that are
    already correct.
15. If the user enters a question, preserve it as a question.

EXAMPLES:

Input: how you are
Output: How are you?

Input: i am go to college yesterday
Output: I went to college yesterday.

Input: she don't likes playing cricket
Output: She doesn't like playing cricket.

Input: i want learn machine learning
Output: I want to learn machine learning.

IMPORTANT:

Return only the corrected English text.
Do not provide explanations, headings, or answers
to the user's question.

USER INPUT:
{user_input}
"""

    return generate_ai_response(instruction)


# ==========================================
# AI-BASED PROFESSIONAL PROMPT ENHANCEMENT
# ==========================================

def enhance_prompt(user_input):

    if not user_input or not user_input.strip():
        return ""

    instruction = f"""
You are a professional AI Prompt Engineering Assistant
and an expert in Natural Language Processing.

Your task is to transform the user's original idea
into a clear, detailed, structured, and professional
AI prompt.

REQUIREMENTS:

1. Understand the user's original intention.
2. Identify the main topic and objective.
3. Improve grammar, spelling, and vocabulary.
4. Organize instructions logically.
5. Add relevant context when appropriate.
6. Include useful output requirements.
7. Preserve the original meaning.
8. Do not invent personal details or facts.
9. Do not answer the user's request.
10. Avoid unnecessary repetition.
11. Make the prompt specific and actionable.
12. When appropriate, include a suitable role,
    such as teacher, researcher, programmer, or expert.
13. Include clear instructions about the expected
    explanation, format, and level of detail.
14. Make the resulting prompt easy for an AI system
    to understand and follow.

EXAMPLE:

User input:
Explain machine learning.

Enhanced prompt:
Act as an experienced machine learning teacher.
Explain machine learning in simple, beginner-friendly
English. Cover its definition, working principles,
main types, practical applications, and examples.
Organize the explanation using clear headings.

IMPORTANT:

Return only the enhanced professional prompt.
Do not answer the original request.

USER INPUT:
{user_input}
"""

    return generate_ai_response(instruction)
