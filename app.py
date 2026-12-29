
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
# INPUT SECTION
# ==========================================

st.subheader("📝 Input")

user_input = st.text_area(
    "Write or paste your English text:",
    height=150,
    placeholder="Example: how you are?",
    key="user_input"
)

st.caption(
    "Enter your sentence, question, paragraph, or idea."
)


# ==========================================
# AUTOMATIC ENGLISH CORRECTION
# ==========================================

current_input = user_input.strip()

# Detect whether the input has changed.
previous_input = st.session_state.get(
    "correction_input",
    None
)

if current_input != previous_input:

    # Clear previous correction and prompt results.
    st.session_state.pop("corrected_text", None)
    st.session_state.pop("original_text", None)
    st.session_state.pop("enhanced_prompt", None)
    st.session_state.pop("enhancement_input", None)
    st.session_state.pop("correction_error", None)

    if not current_input:

        st.session_state.pop("correction_input", None)

    else:

        with st.spinner("Correcting your English..."):

            try:

                corrected_result = correct_english(current_input)

                if not corrected_result or not corrected_result.strip():

                    raise ValueError(
                        "Gemini returned an empty correction."
                    )

                st.session_state["original_text"] = current_input

                st.session_state["corrected_text"] = (
                    corrected_result.strip()
                )

                # Remember which input produced this result.
                st.session_state["correction_input"] = current_input

            except Exception as error:

                st.session_state["correction_input"] = current_input

                st.session_state["correction_error"] = str(error)


# ==========================================
# ORIGINAL AND CORRECTED TEXT
# ==========================================

if current_input:

    st.divider()

    st.subheader("📊 English Correction Results")

    if st.session_state.get("correction_error"):

        st.error(
            "English correction failed: "
            + st.session_state["correction_error"]
        )

    elif (
        st.session_state.get("correction_input") == current_input
        and "corrected_text" in st.session_state
    ):

        original_col, corrected_col = st.columns(2)

        with original_col:

            st.markdown("**Original Text**")

            st.container(border=True).write(
                st.session_state["original_text"]
            )

        with corrected_col:

            st.markdown("**Corrected Text**")

            st.container(border=True).write(
                st.session_state["corrected_text"]
            )

        st.download_button(
            "⬇️ Download Corrected Text",
            data=st.session_state["corrected_text"],
            file_name="corrected_english.txt",
            mime="text/plain"
        )


# ==========================================
# PROFESSIONAL AI PROMPT ENHANCEMENT
# ==========================================

st.divider()

st.subheader("🚀 Professional AI Prompt Enhancement")

st.write(
    "Transform your original idea into a clear, "
    "structured and professional AI prompt."
)

enhancement_button = st.button(
    "✨ Enhance Professional AI Prompt",
    use_container_width=True
)


# ==========================================
# GENERATE PROFESSIONAL AI PROMPT
# ==========================================

if enhancement_button:

    if not current_input:

        st.warning("Please enter your input first.")

    else:

        with st.spinner(
            "Generating your professional AI prompt..."
        ):

            try:

                enhanced_result = enhance_prompt(current_input)

                if not enhanced_result or not enhanced_result.strip():

                    raise ValueError(
                        "Gemini returned an empty prompt."
                    )

                st.session_state["enhanced_prompt"] = (
                    enhanced_result.strip()
                )

                st.session_state["enhancement_input"] = current_input

                st.success(
                    "Professional AI prompt generated successfully!"
                )

            except Exception as error:

                st.error(
                    "Prompt enhancement failed: " + str(error)
                )


# ==========================================
# DISPLAY PROFESSIONAL AI PROMPT
# ==========================================

if (
    st.session_state.get("enhancement_input") == current_input
    and st.session_state.get("enhanced_prompt")
):

    st.markdown("**Enhanced Professional AI Prompt**")

    st.container(border=True).write(
        st.session_state["enhanced_prompt"]
    )

    st.download_button(
        "⬇️ Download Enhanced AI Prompt",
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
