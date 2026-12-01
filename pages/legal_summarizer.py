import os
import streamlit as st
from utils.pdf_reader import extract_text_from_pdf
from utils.summarizer import summarize_document
from utils.pdf_generator import create_pdf
from components.sidebar import show_sidebar

# -----------------------------------------
# 1. PAGE CONFIG (MUST BE FIRST)
# -----------------------------------------
st.set_page_config(
    page_title="Legal Document Analyzer | NyayaSaathi",
    page_icon="📄",
    layout="wide"
)

# -----------------------------------------
# 2. RENDER SIDEBAR & LOAD CSS
# -----------------------------------------
show_sidebar()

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
st.title("📄 Legal Document Analyzer")
st.caption("Upload a legal document in PDF format or paste text to extract insights and generate summaries.")

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# Initialize Session State Key for Summary Output
if "current_summary" not in st.session_state:
    st.session_state.current_summary = ""

# -----------------------------------------
# 4. MAIN LAYOUT & WORKFLOW
# -----------------------------------------
col1, col2 = st.columns(2)

document_text = ""

with col1:
    st.subheader("📥 Input Document")
    
    tab_pdf, tab_text = st.tabs(["📄 Upload PDF", "✍️ Paste Text"])

    with tab_pdf:
        uploaded_file = st.file_uploader(
            "Upload a Legal PDF",
            type=["pdf"],
            key="pdf_analyzer_uploader"
        )
        
        if uploaded_file is not None:
            # Save uploaded PDF to local folder
            os.makedirs("uploads", exist_ok=True)
            file_path = os.path.join("uploads", uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
                
            st.success("✅ PDF Uploaded Successfully")
            
            # Extract Text
            with st.spinner("Extracting text from PDF..."):
                document_text = extract_text_from_pdf(uploaded_file)

            with st.expander("📖 View Extracted Text"):
                st.write(document_text)

    with tab_text:
        pasted_text = st.text_area(
            "Paste Legal Text",
            height=200,
            placeholder="Paste raw contract or legal text here...",
            key="analyzer_pasted_text"
        )
        if pasted_text:
            document_text = pasted_text

    btn_analyze = st.button("📄 Generate Legal Summary", use_container_width=True, key="btn_run_analysis")

with col2:
    st.subheader("📑 Analysis & Summary")

    if btn_analyze:
        if not document_text.strip():
            st.warning("Please upload a valid PDF or enter legal text first.")
        else:
            with st.spinner("Analyzing document structure and legal clauses..."):
                st.session_state.current_summary = summarize_document(document_text)

            if "summary_count" in st.session_state:
                st.session_state.summary_count += 1

    # Render Summary & Download Button if present in session state
    if st.session_state.current_summary:
        if st.session_state.current_summary.startswith("Error"):
            st.error(st.session_state.current_summary)
        else:
            st.success("✅ Document Analysis Complete!")

            with st.container(border=True):
                st.markdown(st.session_state.current_summary)

            # Fixed: Calling create_pdf(st.session_state.current_summary) without title keyword
            try:
                pdf_bytes = create_pdf(st.session_state.current_summary)
                st.download_button(
                    label="⬇️ Download Summary PDF",
                    data=pdf_bytes,
                    file_name="Legal_Summary.pdf",
                    mime="application/pdf",
                    key="btn_download_analysis_pdf",
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"Failed to generate PDF download: {str(e)}")

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)