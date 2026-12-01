import streamlit as st
import streamlit.components.v1 as components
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
st.subheader("💬 Previous Chats")
if len(st.session_state.messages) == 0:
    st.info("No previous chats.")
else:
    if st.button("🗑 Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
    for chat in reversed(st.session_state.messages):
        with st.expander(chat["question"]):
            st.markdown("### 🤖 NyayaAI")
            st.write(chat["answer"])
            copy_button(chat["answer"])
            st.markdown(
    '<hr class="section-divider">',
    unsafe_allow_html=True
)