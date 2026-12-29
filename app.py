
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
# CUSTOM CSS - IMPROVED FONT SIZE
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
    margin-bottom: 30px;
}

h2 {
    font-size: 27px !important;
}

h3 {
    font-size: 23px !important;
}

.stTextArea label {
    font-size: 18px !important;
    font-weight: 600 !important;
}

.stTextArea textarea {
    font-size: 19px !important;
    line-height: 1.6 !important;
}

.stButton button {
    min-height: 55px;
    font-size: 17px !important;
    font-weight: 600 !important;
    border-radius: 10px;
}

.stDownloadButton button {
    font-size: 16px !important;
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
    'Improve your English writing and transform your ideas '
    'into professional AI prompts.'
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
    height=170,
    placeholder="Enter your sentence, paragraph, or idea here...",
    key="user_input"
)

st.caption(
    "Enter your English text and select one of the two options below."
)


# ==========================================
# GENERATE OPTIONS
# ==========================================

st.subheader("Choose what you want to generate")

col1, col2 = st.columns(2)

with col1:

    correct_button = st.button(
        "✍️ Generate Correct Result",
        use_container_width=True
    )

with col2:

    enhance_button = st.button(
        "✨ Enhance AI Prompt",
        use_container_width=True
    )


# ==========================================
# CLEAR OLD OUTPUT WHEN NEW ACTION STARTS
# ==========================================

if correct_button or enhance_button:

    st.session_state.pop("corrected_text", None)
    st.session_state.pop("original_text", None)
    st.session_state.pop("enhanced_prompt", None)

    st.session_state.pop("result_input", None)
    st.session_state.pop("result_type", None)
    st.session_state.pop("result_error", None)


# ==========================================
# ENGLISH CORRECTION
# ==========================================

if correct_button:

    if not user_input.strip():

        st.warning("Please enter your English text first.")

    else:

        with st.spinner("Analyzing and correcting your English..."):

            try:

                corrected_result = correct_english(user_input)

                if not corrected_result or not corrected_result.strip():

                    raise ValueError(
                        "No corrected text was returned."
                    )

                st.session_state["original_text"] = user_input.strip()

                st.session_state["corrected_text"] = (
                    corrected_result.strip()
                )

                st.session_state["result_input"] = user_input.strip()

                st.session_state["result_type"] = "correction"

            except Exception as error:

                st.session_state["result_error"] = str(error)
                st.session_state["result_type"] = "correction"


# ==========================================
# PROFESSIONAL AI PROMPT ENHANCEMENT
# ==========================================

if enhance_button:

    if not user_input.strip():

        st.warning("Please enter your text first.")

    else:

        with st.spinner(
            "Creating your professional AI prompt..."
        ):

            try:

                enhanced_result = enhance_prompt(user_input)

                if not enhanced_result or not enhanced_result.strip():

                    raise ValueError(
                        "Gemini returned an empty prompt."
                    )

                st.session_state["enhanced_prompt"] = (
                    enhanced_result.strip()
                )

                st.session_state["result_input"] = user_input.strip()

                st.session_state["result_type"] = "enhancement"

            except Exception as error:

                st.session_state["result_error"] = str(error)
                st.session_state["result_type"] = "enhancement"


# ==========================================
# DISPLAY ONLY THE SELECTED RESULT
# ==========================================

current_input = user_input.strip()

result_is_current = (
    st.session_state.get("result_input") == current_input
)


if (
    result_is_current
    and st.session_state.get("result_type") == "correction"
):

    if st.session_state.get("result_error"):

        st.error(
            "English correction failed: "
            + st.session_state["result_error"]
        )

    else:

        st.divider()

        st.subheader("📊 English Correction Results")

        original_col, corrected_col = st.columns(2)

        with original_col:

            st.markdown("### Original Text")

            st.text_area(
                "Original",
                value=st.session_state["original_text"],
                height=190,
                disabled=True,
                key="original_display",
                label_visibility="collapsed"
            )

        with corrected_col:

            st.markdown("### Corrected Text")

            st.text_area(
                "Corrected",
                value=st.session_state["corrected_text"],
                height=190,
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


elif (
    result_is_current
    and st.session_state.get("result_type") == "enhancement"
):

    if st.session_state.get("result_error"):

        st.error(
            "Prompt enhancement failed: "
            + st.session_state["result_error"]
        )

    else:

        st.divider()

        st.subheader("🚀 Professional AI Prompt Enhancement")

        st.text_area(
            "Enhanced Professional Prompt",
            value=st.session_state["enhanced_prompt"],
            height=280,
            disabled=True,
            key="enhanced_display"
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
        <p style="font-size:16px;">
            Built with Python, NLP, Streamlit and Google Gemini AI ✨
        </p>
    </center>
    """,
    unsafe_allow_html=True
)
