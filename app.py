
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
    font-size: 38px;
    font-weight: 800;
    color: #6685C5;
    margin-bottom: 10px;
}

.sub-title {
    text-align: center;
    font-size: 19px;
    color: gray;
    margin-bottom: 25px;
}

.stTextArea label {
    font-size: 19px !important;
    font-weight: 600 !important;
}

.stTextArea textarea {
    font-size: 19px !important;
    line-height: 1.6 !important;
}

.stButton button,
.stFormSubmitButton button {
    min-height: 58px;
    font-size: 17px !important;
    font-weight: 700 !important;
    border-radius: 10px;
}

h2 {
    font-size: 27px !important;
}

h3 {
    font-size: 23px !important;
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
    'Improve your English and transform your ideas '
    'into professional AI prompts.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# INPUT AND GENERATION OPTIONS
# ==========================================

st.subheader("📝 Input")

with st.form("main_generator_form"):

    submitted_text = st.text_area(
        "Write or paste your English text:",
        height=170,
        placeholder=(
            "Example: how you are?\n"
            "I want to learn machine learning.\n"
            "Explain artificial intelligence."
        ),
        key="main_text_input"
    )

    st.caption(
        "Enter your sentence, paragraph, question, or idea."
    )

    st.subheader("Choose what you want to generate")

    col1, col2 = st.columns(2)

    with col1:

        correct_button = st.form_submit_button(
            "✍️ Generate Correct Result",
            use_container_width=True
        )

    with col2:

        enhance_button = st.form_submit_button(
            "✨ Enhance AI Prompt",
            use_container_width=True
        )


# ==========================================
# PROCESS THE LATEST SUBMITTED INPUT
# ==========================================

if correct_button or enhance_button:

    # Always use the latest submitted text.
    current_text = submitted_text.strip()

    # Clear the previous output before generating.
    st.session_state.pop("corrected_text", None)
    st.session_state.pop("original_text", None)
    st.session_state.pop("enhanced_prompt", None)
    st.session_state.pop("result_type", None)
    st.session_state.pop("result_error", None)

    if not current_text:

        st.warning("Please enter some English text first.")

    elif correct_button:

        # ======================================
        # ENGLISH CORRECTION
        # ======================================

        with st.spinner(
            "Analyzing and correcting your English..."
        ):

            try:

                result = correct_english(current_text)

                if not result or not result.strip():

                    raise ValueError(
                        "No corrected text was returned."
                    )

                st.session_state["original_text"] = current_text

                st.session_state["corrected_text"] = (
                    result.strip()
                )

                st.session_state["result_type"] = "correction"

            except Exception as error:

                st.session_state["result_error"] = str(error)
                st.session_state["result_type"] = "correction"

    elif enhance_button:

        # ======================================
        # PROFESSIONAL AI PROMPT ENHANCEMENT
        # ======================================

        with st.spinner(
            "Gemini AI is creating your professional prompt..."
        ):

            try:

                result = enhance_prompt(current_text)

                if not result or not result.strip():

                    raise ValueError(
                        "Gemini returned an empty prompt."
                    )

                st.session_state["enhanced_prompt"] = (
                    result.strip()
                )

                st.session_state["result_type"] = "enhancement"

            except Exception as error:

                st.session_state["result_error"] = str(error)
                st.session_state["result_type"] = "enhancement"


# ==========================================
# DISPLAY SELECTED RESULT
# ==========================================

result_type = st.session_state.get("result_type")

if result_type == "correction":

    st.divider()

    st.subheader("📊 English Correction Results")

    if st.session_state.get("result_error"):

        st.error(
            "Correction failed: "
            + st.session_state["result_error"]
        )

    else:

        original_col, corrected_col = st.columns(2)

        with original_col:

            st.markdown("### Original Text")

            st.code(
                st.session_state["original_text"],
                language=None
            )

        with corrected_col:

            st.markdown("### Corrected Text")

            st.code(
                st.session_state["corrected_text"],
                language=None
            )


elif result_type == "enhancement":

    st.divider()

    st.subheader("🚀 Professional AI Prompt Enhancement")

    if st.session_state.get("result_error"):

        st.error(
            "Prompt enhancement failed: "
            + st.session_state["result_error"]
        )

    else:

        st.markdown("### Enhanced Professional AI Prompt")

        st.code(
            st.session_state["enhanced_prompt"],
            language=None
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <center>
        <p style="font-size:17px;">
            Built with Python, NLP, Streamlit and Google Gemini AI ✨
        </p>
    </center>
    """,
    unsafe_allow_html=True
)
