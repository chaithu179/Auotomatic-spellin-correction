
import streamlit as st

from prompt_enhancer import correct_english, enhance_prompt


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI English Correction & Prompt Enhancer",
    page_icon="✨",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.main-title {
    text-align: center;
    font-size: 32px;
    font-weight: bold;
    color: #4B65A5;
}

.sub-title {
    text-align: center;
    font-size: 16px;
    color: gray;
    margin-bottom: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# AUTOMATIC ENGLISH CORRECTION
# ==========================================

def automatically_correct_text():

    text = st.session_state.get("user_input", "").strip()

    # CLEAR OLD RESULTS
    st.session_state.pop("corrected_text", None)
    st.session_state.pop("original_text", None)
    st.session_state.pop("correction_error", None)

    # CLEAR OLD PROMPT ENHANCEMENT
    st.session_state.pop("enhanced_prompt", None)
    st.session_state.pop("enhancement_input", None)

    if not text:
        return

    try:

        corrected = correct_english(text)

        if not corrected or not corrected.strip():

            st.session_state["correction_error"] = (
                "No corrected text was returned. Please try again."
            )

            return

        st.session_state["original_text"] = text

        st.session_state["corrected_text"] = corrected.strip()

        st.session_state["correction_input"] = text

    except Exception as error:

        st.session_state["correction_error"] = str(error)


# ==========================================
# APPLICATION HEADER
# ==========================================

st.markdown(
    '<div class="main-title">'
    '✨ AI English Correction & Prompt Enhancer'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Correct English sentences and transform your ideas '
    'into clear, professional AI prompts.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# USER INPUT
# ==========================================

st.subheader("📝 Enter Your Text")

user_input = st.text_area(
    "Write or paste your English text:",
    height=180,
    placeholder=(
        "Example: how you are? "
        "i want to learn machine learning. "
        "explain me about artificial intelligence."
    ),
    key="user_input",
    on_change=automatically_correct_text
)

st.caption(
    "Your English correction will update automatically when you change the input."
)


# ==========================================
# AUTOMATIC CORRECTION OUTPUT
# ==========================================

if st.session_state.get("correction_error"):

    st.error(
        "English correction failed: "
        + st.session_state["correction_error"]
    )


if (
    st.session_state.get("corrected_text")
    and st.session_state.get("correction_input") == user_input.strip()
):

    st.divider()

    st.subheader("📊 English Correction Results")

    original_col, corrected_col = st.columns(2)

    with original_col:

        st.markdown("**Original Text**")

        st.text_area(
            "Original text",
            value=st.session_state["original_text"],
            height=200,
            disabled=True,
            key="original_display",
            label_visibility="collapsed"
        )

    with corrected_col:

        st.markdown("**Corrected Text**")

        st.text_area(
            "Corrected text",
            value=st.session_state["corrected_text"],
            height=200,
            disabled=True,
            key="corrected_display",
            label_visibility="collapsed"
        )

    st.download_button(
        "⬇️ Download Corrected Text",
        data=st.session_state["corrected_text"],
        file_name="corrected_english.txt",
        mime="text/plain"
    )


# ==========================================
# AI PROMPT ENHANCEMENT BUTTON
# ==========================================

st.divider()

st.subheader("✨ Professional AI Prompt Enhancement")

enhancement_button = st.button(
    "Enhance AI Prompt",
    use_container_width=True
)


# ==========================================
# AI PROMPT ENHANCEMENT
# ==========================================

if enhancement_button:

    if not user_input.strip():

        st.warning(
            "Please enter some text before enhancing the prompt."
        )

    else:

        with st.spinner(
            "Gemini AI is creating your professional prompt..."
        ):

            try:

                enhanced_result = enhance_prompt(user_input)

                if not enhanced_result or not enhanced_result.strip():

                    st.warning(
                        "Gemini returned an empty prompt. Please try again."
                    )

                else:

                    st.session_state["enhanced_prompt"] = (
                        enhanced_result.strip()
                    )

                    st.session_state["enhancement_input"] = (
                        user_input.strip()
                    )

                    st.success(
                        "Professional AI prompt generated successfully!"
                    )

            except Exception as error:

                st.error(
                    "Unable to enhance the AI prompt."
                )

                st.exception(error)


# ==========================================
# DISPLAY ENHANCED PROMPT
# ==========================================

if (
    st.session_state.get("enhanced_prompt")
    and st.session_state.get("enhancement_input") == user_input.strip()
):

    st.subheader("🚀 Enhanced Professional AI Prompt")

    st.text_area(
        "Enhanced prompt",
        value=st.session_state["enhanced_prompt"],
        height=280,
        disabled=True,
        key="enhanced_display",
        label_visibility="collapsed"
    )

    st.download_button(
        "⬇️ Download Enhanced Prompt",
        data=st.session_state["enhanced_prompt"],
        file_name="enhanced_ai_prompt.txt",
        mime="text/plain"
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <center>
        Built with Python, NLP, Streamlit and Google Gemini AI ✨
    </center>
    """,
    unsafe_allow_html=True
)
