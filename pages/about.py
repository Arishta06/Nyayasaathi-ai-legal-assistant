import streamlit as st

# --------------------------------------------------
# 1. PAGE CONFIG (MUST BE AT THE VERY TOP)
# --------------------------------------------------
st.set_page_config(
    page_title="About | NyayaSaathi",
    page_icon="⚖️",
    layout="wide"
)

from components.sidebar import show_sidebar

# Render Sidebar
show_sidebar()

# --------------------------------------------------
# 2. LOAD CSS THEME (WITH SAFE FALLBACK)
# --------------------------------------------------
theme = st.session_state.get("theme", "Dark")
css_file = "assets/css/dark.css" if theme == "Dark" else "assets/css/light.css"

try:
    with open(css_file) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

# --------------------------------------------------
# 3. HEADER & MISSION
# --------------------------------------------------
st.title("⚖️ About NyayaSaathi")
st.caption("AI-Powered Indian Legal Assistant")

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

col1, col2 = st.columns([3, 2])

with col1:
    st.subheader("🎯 Our Mission")
    st.write(
        """
        Legal jargon and complex documentation create high barriers to understanding individual rights under Indian law. 
        **NyayaSaathi** bridges this gap by leveraging Generative AI to simplify legal terms, analyze contracts, summarize court documents, 
        and provide instant legal clarification.
        """
    )
    st.write(
        """
        Designed for accessibility, NyayaSaathi assists citizens in recognizing their statutory rights, helps students 
        deconstruct legal frameworks, and aids legal researchers in rapid documentation overview.
        """
    )

with col2:
    with st.container(border=True):
        st.markdown("### 💡 Core Capabilities")
        st.markdown("- **Instant Legal QA**: Answers questions based on Indian penal statutes and constitutional law.")
        st.markdown("- **Document Summarization**: Extracts key liabilities, clauses, and action points from legal PDFs.")
        st.markdown("- **Plain Language Simplification**: Converts legalese into clear, non-technical explanations.")
        st.markdown("- **Statutory Search**: Facilitates quick reference checks across IPC sections and Articles.")

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# --------------------------------------------------
# 4. KEY MODULES
# --------------------------------------------------
st.subheader("🛠️ Key Modules")

m_col1, m_col2, m_col3 = st.columns(3)

with m_col1:
    with st.container(border=True):
        st.markdown("#### 🤖 AI Legal Chatbot")
        st.write("Provides interactive QA on constitutional rights, bail processes, FIR procedures, and legal guidelines.")

with m_col2:
    with st.container(border=True):
        st.markdown("#### 📄 Legal Summarizer")
        st.write("Upload complex legal documents to generate concise executive summaries with highlighted critical terms.")

with m_col3:
    with st.container(border=True):
        st.markdown("#### 📝 Legal Simplifier")
        st.write("Translates dense contractual clauses, notices, and legal agreements into plain everyday language.")

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# --------------------------------------------------
# 5. TECH STACK & FOOTER
# --------------------------------------------------
st.subheader("⚙️ Technical Architecture")

t_col1, t_col2, t_col3, t_col4 = st.columns(4)

with t_col1:
    st.metric("Language", "Python")
with t_col2:
    st.metric("Frontend Engine", "Streamlit")
with t_col3:
    st.metric("AI Core", "Gemini AI API")
with t_col4:
    st.metric("Document Reader", "PyPDF2 / pdfplumber")

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

st.warning(
    "**⚠️ Disclaimer**: NyayaSaathi is an AI-assisted information tool and does not constitute formal legal counsel. For representation or specialized legal advice, please consult a registered advocate."
)

st.caption("NyayaSaathi © 2026 • Built with Python, Streamlit & Gemini AI")