import streamlit as st
from utils.gemini import ask_gemini
from components.sidebar import show_sidebar

# -----------------------------------------
# 1. PAGE CONFIG
# -----------------------------------------
st.set_page_config(
    page_title="NyayaSaathi - Legal Search",
    page_icon="🔍",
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
st.title("🔍 Legal Search")
st.caption("Search Indian acts, constitutional articles, IPC/BNS sections, and legal provisions.")
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# Initialize Session State Key for Search Output
if "current_search_result" not in st.session_state:
    st.session_state.current_search_result = ""

# -----------------------------------------
# 4. SEARCH INTERFACE
# -----------------------------------------
search_query = st.text_input(
    "Search",
    placeholder="e.g., What is Article 21? or How do protective orders affect parental responsibilities?",
    key="legal_search_input"
)

st.markdown("##### 💡 Try Asking")
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("What is Article 21?", use_container_width=True):
        search_query = "What is Article 21?"
    if st.button("Explain FIR", use_container_width=True):
        search_query = "Explain FIR"

with col2:
    if st.button("What is Bail?", use_container_width=True):
        search_query = "What is Bail?"
    if st.button("Consumer Rights", use_container_width=True):
        search_query = "Consumer Rights"

with col3:
    if st.button("Property Law", use_container_width=True):
        search_query = "Property Law"
    if st.button("Cyber Crime", use_container_width=True):
        search_query = "Cyber Crime"

st.markdown("<br>", unsafe_allow_html=True)

btn_search = st.button("🔍 Search", use_container_width=True, key="btn_run_search")

if btn_search:
    if not search_query.strip():
        st.warning("Please enter a legal topic or query.")
    else:
        with st.spinner("Searching legal databases and statutes..."):
            prompt = (
                "You are an Indian legal expert. Answer the following legal search query in detail. "
                "Provide relevant Indian laws, constitutional articles, IPC/BNS sections, or legal precedents where applicable:\n\n"
                f"Query: {search_query}"
            )
            st.session_state.current_search_result = ask_gemini(prompt)

        if "search_count" in st.session_state:
            st.session_state.search_count += 1

# -----------------------------------------
# 5. RENDER RESULTS
# -----------------------------------------
if st.session_state.current_search_result:
    if st.session_state.current_search_result.startswith("Error"):
        st.error(st.session_state.current_search_result)
    else:
        st.success("Search Completed")
        st.markdown("### 📖 Result")
        with st.container(border=True):
            st.markdown(st.session_state.current_search_result)

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)