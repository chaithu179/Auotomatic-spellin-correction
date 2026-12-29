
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
# CLEAR PREVIOUS RESULTS WHEN INPUT CHANGES
# ==========================================

def clear_previous_results():

    st.session_state.pop("corrected_text", None)
    st.session_state.pop("original_text", None)
    st.session_state.pop("enhanced_prompt", None)

    st.session_state.pop("correction_input", None)
    st.session_state.pop("enhancement_input", None)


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
    on_change=clear_previous_results
)

st.caption(
    "Enter a sentence, paragraph, question, or your own idea."
)


# ==========================================
# ACTION BUTTONS
# ==========================================

col1, col2 = st.columns(2)

with col1:

    correction_button = st.button(
        "✍️ Correct English",
        use_container_width=True
    )

with col2:

    enhancement_button = st.button(
        "✨ Enhance AI Prompt",
        use_container_width=True
    )


# ==========================================
# ENGLISH CORRECTION
# ==========================================

if correction_button:

    if not user_input.strip():

        st.warning("Please enter some text first.")

    else:

        with st.spinner(
            "Analyzing and correcting your English..."
        ):

            try:

                corrected_text = correct_english(user_input)

                if not corrected_text or not corrected_text.strip():

                    st.warning(
                        "No corrected text was returned. Please try again."
                    )

                else:

                    st.session_state["original_text"] = user_input

                    st.session_state["corrected_text"] = (
                        corrected_text.strip()
                    )

                    st.session_state["correction_input"] = user_input

                    # Clear the previous enhanced prompt
                    st.session_state.pop("enhanced_prompt", None)
                    st.session_state.pop("enhancement_input", None)

                    st.success(
                        "English correction completed successfully!"
                    )

            except Exception as error:

                st.error(
                    "English correction could not be completed."
                )

                st.exception(error)


# ==========================================
# DISPLAY CORRECTION RESULTS
# ==========================================

if (
    "corrected_text" in st.session_state
    and st.session_state.get("correction_input") == user_input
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

                    st.session_state["enhancement_input"] = user_input

                    # Clear previous correction result
                    st.session_state.pop("corrected_text", None)
                    st.session_state.pop("original_text", None)
                    st.session_state.pop("correction_input", None)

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
    "enhanced_prompt" in st.session_state
    and st.session_state.get("enhancement_input") == user_input
):

    st.divider()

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
