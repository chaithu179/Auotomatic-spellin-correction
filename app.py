
import re
import streamlit as st
import language_tool_python
from spellchecker import SpellChecker


# =====================================
# INITIALIZE CORRECTION TOOLS
# =====================================

@st.cache_resource
def load_correction_tools():

    spell = SpellChecker()
    grammar = language_tool_python.LanguageTool("en-US")

    return spell, grammar


spell, grammar_tool = load_correction_tools()


# =====================================
# STEP 1: HANDLE REPEATED LETTERS
# =====================================

def normalize_repeated_letters(word):

    # KEEP CORRECTLY SPELLED WORDS UNCHANGED
    if word.lower() in spell:
        return word

    # FIND WORDS WITH EXCESSIVE REPEATED LETTERS
    pattern = r"(.)\1{2,}"

    if not re.search(pattern, word.lower()):
        return word

    # TRY REDUCING REPEATED LETTERS
    for count in [2, 1]:

        candidate = re.sub(
            pattern,
            lambda match: match.group(1) * count,
            word.lower()
        )

        # ACCEPT ONLY WORDS IN THE DICTIONARY
        if candidate in spell:
            return candidate

    return word


# =====================================
# STEP 2: AUTOMATIC SPELLING CORRECTION
# =====================================

def correct_spelling(text):

    words = re.findall(
        r"[A-Za-z]+|[^A-Za-z]+",
        text
    )

    corrected_words = []

    for word in words:

        if not word.isalpha():
            corrected_words.append(word)
            continue

        # HANDLE EXCESSIVE REPEATED LETTERS
        normalized = normalize_repeated_letters(word)

        # CHECK ENGLISH SPELLING
        if normalized.lower() in spell:
            corrected = normalized

        else:
            corrected = spell.correction(normalized)

        if corrected is None:
            corrected = normalized

        # PRESERVE CAPITALIZATION
        if word.isupper():
            corrected = corrected.upper()

        elif word.istitle():
            corrected = corrected.capitalize()

        corrected_words.append(corrected)

    return "".join(corrected_words)


# =====================================
# STEP 3: AUTOMATIC GRAMMAR CORRECTION
# =====================================

def correct_grammar(text):

    if not text or not text.strip():
        return ""

    # DETECT GRAMMAR MISTAKES
    mistakes = grammar_tool.check(text)

    # APPLY GRAMMAR CORRECTIONS
    corrected = language_tool_python.utils.correct(
        text,
        mistakes
    )

    return corrected.strip()


# =====================================
# STEP 4: COMPLETE CORRECTION SYSTEM
# =====================================

def correct_text(original_text):

    if not original_text or not original_text.strip():
        return ""

    # FIRST: SPELLING CORRECTION
    spelling_result = correct_spelling(original_text)

    # SECOND: GRAMMAR CORRECTION
    grammar_result = correct_grammar(spelling_result)

    return grammar_result


# =====================================
# STEP 5: STREAMLIT WEB APPLICATION
# =====================================

st.set_page_config(
    page_title="SmartText AI",
    page_icon="✍️",
    layout="centered"
)

st.title("SmartText AI")

st.subheader(
    "Automatic English Spelling and Grammar Correction"
)

st.write(
    "Enter English text with spelling, grammar, "
    "repeated-letter or sentence-formation mistakes."
)

# CUSTOMIZE THIS: CHANGE THE PLACEHOLDER IF NEEDED
user_text = st.text_area(
    "Enter your original text:",
    placeholder="Type any English sentence here...",
    height=160
)

if st.button("Correct My Text", type="primary"):

    if not user_text.strip():

        st.warning("Please enter some text.")

    else:

        try:

            with st.spinner("Correcting your English..."):

                corrected_text = correct_text(user_text)

            st.subheader("Original Text")
            st.write(user_text)

            st.subheader("Corrected Text")
            st.success(corrected_text)

            if corrected_text == user_text:
                st.info(
                    "No changes were suggested by the correction tools."
                )

        except Exception as error:

            st.error(
                f"Something went wrong: {error}"
            )

