
import re
import streamlit as st
import language_tool_python
from spellchecker import SpellChecker
from prompt_enhancer import enhance_prompt


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Automatic Prompt Correction",
    page_icon="✍️",
    layout="centered"
)


# ==========================================
# INITIALIZE CORRECTION TOOLS
# ==========================================

@st.cache_resource
def load_tools():
    spell = SpellChecker()
    grammar = language_tool_python.LanguageTool("en-US")
    return spell, grammar


spell, grammar_tool = load_tools()


# ==========================================
# STEP 1: REPEATED LETTER CORRECTION
# ==========================================

def correct_repeated_letters(word):

    if word.lower() in spell:
        return word

    pattern = r"(.)\1{2,}"

    if not re.search(pattern, word.lower()):
        return word

    for count in [2, 1]:

        candidate = re.sub(
            pattern,
            lambda match: match.group(1) * count,
            word.lower()
        )

        if candidate in spell:
            return candidate

    return word


# ==========================================
# STEP 2: SPELLING CORRECTION
# ==========================================

def correct_spelling(text):

    words = re.findall(
        r"[A-Za-z]+|[^A-Za-z]+",
        text
    )

    result = []

    for word in words:

        if not word.isalpha():
            result.append(word)
            continue

        normalized = correct_repeated_letters(word)

        if normalized.lower() in spell:
            corrected = normalized
        else:
            corrected = spell.correction(normalized.lower())

        if corrected is None:
            corrected = normalized

        if word.isupper():
            corrected = corrected.upper()

        elif word.istitle():
            corrected = corrected.capitalize()

        result.append(corrected)

    return "".join(result)


# ==========================================
# STEP 3: REMOVE REPEATED WORDS
# ==========================================

def remove_repeated_words(text):

    # REMOVE IMMEDIATE ACCIDENTAL DUPLICATES

    pattern = r"\b(\w+)(\s+\1\b)+"

    return re.sub(
        pattern,
        lambda match: match.group(1),
        text,
        flags=re.IGNORECASE
    )


# ==========================================
# STEP 4: GRAMMAR CORRECTION
# ==========================================

def correct_grammar(text):

    if not text.strip():
        return ""

    matches = grammar_tool.check(text)

    corrected = language_tool_python.utils.correct(
        text,
        matches
    )

    return corrected.strip()


# ==========================================
# STEP 5: COMPLETE ENGLISH CORRECTION
# ==========================================

def correct_text(text):

    if not text or not text.strip():
        return ""

    result = remove_repeated_words(text)

    result = correct_spelling(result)

    result = correct_grammar(result)

    return result.strip()


# ==========================================
# STEP 6: PROFESSIONAL USER INTERFACE
# ==========================================

st.markdown("""
<style>

.main-title {
    text-align: center;
    font-size: 34px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #808080;
    font-size: 15px;
    margin-bottom: 25px;
}

div.stButton > button {
    width: 100%;
    border-radius: 10px;
    height: 45px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# ==========================================
# STEP 7: APPLICATION HEADER
# ==========================================

st.markdown(
    '<div class="main-title">✍️ AI Automatic Prompt Correction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Correct your English and transform simple requests into professional AI prompts.</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# STEP 8: USER INPUT
# ==========================================

st.subheader("📝 Enter Your Text")

user_text = st.text_area(
    "Your input",
    placeholder="Example: explain machine learning",
    height=180,
    label_visibility="collapsed"
)


# ==========================================
# STEP 9: PROCESS INPUT
# ==========================================

if st.button("✨ Correct and Enhance My Prompt", type="primary"):

    if not user_text.strip():

        st.warning("Please enter some text first.")

    else:

        try:

            # ENGLISH CORRECTION

            with st.spinner("Checking spelling and grammar..."):

                corrected_text = correct_text(user_text)

            # AI PROMPT ENHANCEMENT

            with st.spinner("Gemini AI is enhancing your prompt..."):

                enhanced_prompt = enhance_prompt(corrected_text)

            st.session_state["original_text"] = user_text
            st.session_state["corrected_text"] = corrected_text
            st.session_state["enhanced_prompt"] = enhanced_prompt

            st.success("Correction and prompt enhancement completed!")

        except Exception as error:

            st.error(f"Processing error: {error}")


# ==========================================
# STEP 10: DISPLAY RESULTS
# ==========================================

if "corrected_text" in st.session_state:

    st.divider()

    # ORIGINAL INPUT

    st.subheader("📄 Original Input")

    st.text_area(
        "Original",
        value=st.session_state["original_text"],
        height=100,
        disabled=True,
        label_visibility="collapsed",
        key="original_result"
    )

    # CORRECTED ENGLISH

    st.subheader("✅ Corrected English")

    st.text_area(
        "Corrected",
        value=st.session_state["corrected_text"],
        height=120,
        disabled=True,
        label_visibility="collapsed",
        key="corrected_result"
    )

    st.caption("Copy your corrected English text:")

    st.code(
        st.session_state["corrected_text"],
        language=None
    )

    # ENHANCED PROMPT

    st.subheader("🚀 AI-Enhanced Professional Prompt")

    st.text_area(
        "Enhanced prompt",
        value=st.session_state["enhanced_prompt"],
        height=260,
        disabled=True,
        label_visibility="collapsed",
        key="enhanced_result"
    )

    st.caption("Copy your enhanced professional prompt:")

    st.code(
        st.session_state["enhanced_prompt"],
        language=None
    )


# ==========================================
# STEP 11: CLEAR RESULTS
# ==========================================

if st.button("🗑️ Clear Results"):

    for key in [
        "original_text",
        "corrected_text",
        "enhanced_prompt"
    ]:

        st.session_state.pop(key, None)

    st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AI Automatic Prompt Correction System | "
    "Python | Streamlit | PySpellChecker | "
    "LanguageTool | Google Gemini"
)

