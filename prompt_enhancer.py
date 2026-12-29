
def enhance_prompt(user_input):

    if not user_input or not user_input.strip():
        return ""

    client = get_gemini_client()

    instruction = f"""
You are a professional AI Prompt Engineering Assistant.

Transform the user's corrected English input into
a clear, structured, detailed and professional AI prompt.

Requirements:

1. Understand the user's original intention.
2. Identify the main topic and task.
3. Improve clarity and vocabulary.
4. Organize instructions logically.
5. Add relevant context only when appropriate.
6. Include useful output requirements.
7. Preserve the original meaning.
8. Do not invent personal details or facts.
9. Do not answer the user's request.
10. Avoid unnecessary repetition.
11. Make the prompt specific and actionable.

Return only the enhanced professional prompt.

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
