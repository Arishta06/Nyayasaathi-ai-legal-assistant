import streamlit as st
from utils.simplifier import simplify_document
from utils.pdf_reader import extract_text_from_pdf
from components.sidebar import show_sidebar

# -----------------------------------------
# 1. PAGE CONFIG
# -----------------------------------------
st.set_page_config(
    page_title="NyayaSaathi - Legal Simplifier",
    page_icon="⚖️",
    layout="wide"
)

# Render Sidebar
show_sidebar()

# -----------------------------------------
# 2. LOAD CSS
# -----------------------------------------
theme = st.session_state.get("theme", "Dark")
css_file = "assets/css/dark.css" if theme == "Dark" else "assets/css/light.css"

try:
    with open(css_file) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

# -----------------------------------------
# 3. HEADER
# -----------------------------------------
st.title("📝 Legal Simplifier")
st.caption("Convert complex legal documents and jargon into clear, actionable terms.")
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# Initialize Session State Key for Output
if "current_simplified" not in st.session_state:
    st.session_state.current_simplified = ""

# -----------------------------------------
# 4. INPUT AND OUTPUT LAYOUT
# -----------------------------------------
col1, col2 = st.columns(2)

document_text = ""

with col1:
    st.subheader("📥 Input Document")
    tab_text, tab_file = st.tabs(["✍️ Paste Text", "📄 Upload File"])
    
    with tab_text:
        text_input = st.text_area(
            "Paste legal text here:",
            height=250,
            placeholder="Type or paste the legal text you wish to simplify...",
            key="simplifier_text_area"
        )
        if text_input:
            document_text = text_input

    with tab_file:
        uploaded_file = st.file_uploader(
            "Upload a PDF document:",
            type=["pdf"],
            key="simplifier_pdf_uploader"
        )
        if uploaded_file is not None:
            document_text = extract_text_from_pdf(uploaded_file)

with col2:
    st.subheader("📄 Simplified Output")
    
    if st.button("📝 Simplify Legal Language", use_container_width=True, key="btn_run_simplifier"):
        if not document_text.strip():
            st.warning("Please provide legal text or upload a document first.")
        else:
            with st.spinner("Simplifying legal language..."):
                st.session_state.current_simplified = simplify_document(document_text)

            if "simplify_count" in st.session_state:
                st.session_state.simplify_count += 1

    # Render Output
    if st.session_state.current_simplified:
        if st.session_state.current_simplified.startswith("Error"):
            st.error(st.session_state.current_simplified)
        else:
            st.success("Simplified Successfully")
            st.markdown("### 📝 Simplified Version")

            with st.container(border=True):
                st.markdown(st.session_state.current_simplified)

            st.download_button(
                label="⬇️ Download Simplified Text",
                data=st.session_state.current_simplified,
                file_name="Simplified_Legal_Document.txt",
                mime="text/plain",
                key="btn_download_simplified",
                use_container_width=True
            )

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)