import streamlit as st
from components.sidebar import show_sidebar
show_sidebar()
# LOAD CSS
if st.session_state.theme == "Dark":
    css_file = "assets/css/dark.css"
else:
    css_file = "assets/css/light.css"

with open(css_file) as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )
st.set_page_config(
    page_title="NyayaAI",
    page_icon="⚖️",
    layout="wide"
)
from utils.pdf_generator import create_pdf
from utils.gemini import ask_gemini
import streamlit.components.v1 as components
def copy_button(text):
    html = f"""
    <textarea id="copyText" style="display:none;">{text}</textarea>

    <button onclick="copyText()"
    style="
        background:#2563eb;
        color:white;
        padding:10px 18px;
        border:none;
        border-radius:8px;
        cursor:pointer;
        font-size:16px;
    ">
        📋 Copy Response
    </button>

    <script>
    function copyText() {{
        var copy = document.getElementById("copyText");
        copy.style.display = "block";
        copy.select();
        copy.setSelectionRange(0, 99999);
        navigator.clipboard.writeText(copy.value);
        copy.style.display = "none";
        alert("Response Copied!");
    }}
    </script>
    """
    components.html(html, height=60)

st.header("💬 NyayaAI Chat")

question = st.chat_input(
    "Ask your legal question..."
)

# Suggested question support
if st.session_state.question != "":
    question = st.session_state.question
    st.session_state.question = ""

if question:

    # Show User Message
    with st.chat_message("user"):
        st.markdown(question)

    # Loading Animation
    with st.chat_message("assistant"):

        status = st.empty()

        status.info("🤖 NyayaAI is analyzing your question...")

        import time

        time.sleep(0.8)

        status.info("📚 Finding relevant Indian laws...")

        time.sleep(0.8)

        status.info("📖 Reading Constitution and Acts...")

        time.sleep(0.8)

        status.info("⚖ Preparing final answer...")

        answer = ask_gemini(question)
        st.session_state.questions_count += 1

        status.empty()

        st.markdown(answer)

        # Save chat
        st.session_state.messages.append(
            {
                "question": question,
                "answer": answer
            }
        )

        # Copy Button
        copy_button(answer)

        st.write("")

        # TXT Download
        st.download_button(
            "⬇ Download TXT",
            answer,
            file_name="NyayaAI_Answer.txt",
            mime="text/plain"
        )

        # PDF Download
        pdf_file = create_pdf(answer)

        with open(pdf_file, "rb") as pdf:

            st.download_button(
                "📄 Download PDF",
                pdf,
                file_name="NyayaAI_Answer.pdf",
                mime="application/pdf"
            )

        st.warning(
            "⚠ This answer is AI generated and should not replace professional legal advice."
        )
        st.markdown(
    '<hr class="section-divider">',
    unsafe_allow_html=True
)