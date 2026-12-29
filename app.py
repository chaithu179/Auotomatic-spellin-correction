
# ==========================================
# STEP 5: COMPLETE AI ENGLISH CORRECTION
# ==========================================

def correct_text(text):

    if not text or not text.strip():
        return ""

    try:

        # USE GEMINI FOR COMPLETE LANGUAGE CORRECTION
        corrected = enhance_prompt(text)

        return corrected.strip()

    except Exception as error:

        # FALLBACK TO EXISTING SPELLING AND GRAMMAR TOOLS
        result = remove_repeated_words(text)
        result = correct_spelling(result)
        result = correct_grammar(result)

        return result.strip()
