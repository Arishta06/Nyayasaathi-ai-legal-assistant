import re
import os
import streamlit as st

# --------------------------------------------------
# 1. PAGE CONFIG (MUST BE AT THE VERY TOP)
# --------------------------------------------------
st.set_page_config(
    page_title="NyaySaathi - Legal Assistant",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

import streamlit.components.v1 as components
from utils.auth import register_user, login_user
from utils.gemini import ask_gemini
from utils.pdf_reader import extract_text_from_pdf
from utils.summarizer import summarize_document
from utils.simplifier import simplify_document
from utils.pdf_generator import create_pdf
from components.feature_cards import show_feature_cards
from components.sidebar import show_sidebar

# Render Modular Sidebar
show_sidebar()

# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------
def validate_password(password):
    if len(password) < 8:
        return False, "Password must contain at least 8 characters."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."
    if not re.search(r"\d", password):
        return False, "Password must contain at least one number."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must contain at least one special character."
    return True, ""

def copy_button(text):
    html = f"""
    <textarea id="copyText" style="display:none;">{text}</textarea>
    <button onclick="copyText()"
    style="
        background:#2563eb;
        color:white;
        padding:8px 14px;
        border:none;
        border-radius:6px;
        cursor:pointer;
        font-size:14px;
        margin-top:8px;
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
        alert("Response copied to clipboard!");
    }}
    </script>
    """
    components.html(html, height=50)

# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------
defaults = {
    "logged_in": False,
    "username": "",
    "messages": [],
    "question": "",
    "questions_count": 0,
    "summary_count": 0,
    "simplify_count": 0,
    "theme": "Dark"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# --------------------------------------------------
# LOAD CSS THEME
# --------------------------------------------------
css_file = "assets/css/dark.css" if st.session_state.theme == "Dark" else "assets/css/light.css"
try:
    with open(css_file) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except FileNotFoundError:
    pass

# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------
st.title("⚖️ NyayaSaathi")
st.subheader("AI-Powered Indian Legal Assistant")
st.info("Understand Indian laws, summarize legal documents, simplify legal language, and search legal information using Generative AI.")

# --------------------------------------------------
# LOGIN / SIGNUP VIEW (IF NOT LOGGED IN)
# --------------------------------------------------
if not st.session_state.logged_in:
    tab_login, tab_signup = st.tabs(["🔑 Login", "📝 Sign Up"])

    # LOGIN TAB
    with tab_login:
        with st.form("login_form"):
            username = st.text_input("Username", key="login_username")
            password = st.text_input("Password", type="password", key="login_password")
            submit_login = st.form_submit_button("Login", use_container_width=True)

        if submit_login:
            if login_user(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.toast(f"👋 Welcome back, {username}!", icon="🎉")
                st.success("✅ Login Successful!")
                st.rerun()
            else:
                st.error("❌ Invalid Username or Password")

    # SIGN UP TAB
    with tab_signup:
        with st.form("signup_form"):
            new_user = st.text_input("Create Username", key="signup_username")
            new_pass = st.text_input("Create Password", type="password", key="signup_password")
            submit_signup = st.form_submit_button("Create Account", use_container_width=True)

        st.markdown("""
        <div style="color:#ef4444; font-size:13px; margin-top:10px;">
        Password must contain:
        <ul>
        <li>At least 8 characters</li>
        <li>One uppercase letter (A-Z)</li>
        <li>One lowercase letter (a-z)</li>
        <li>One number (0-9)</li>
        <li>One special character (!@#$%^&*)</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

        if submit_signup:
            valid, message = validate_password(new_pass)
            if not valid:
                st.error(f"❌ {message}")
            else:
                if register_user(new_user, new_pass):
                    st.success("✅ Account Created Successfully! Please log in.")
                else:
                    st.error("❌ Username already exists.")

# --------------------------------------------------
# AUTHENTICATED CHATBOT VIEW (IF LOGGED IN)
# --------------------------------------------------
else:
    st.success(f"### 👋 Welcome back, {st.session_state.username}!")
    
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
    show_feature_cards()
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # SUGGESTED QUESTIONS
    st.markdown("### 💡 Recommended Topics")
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("What is Article 21?", use_container_width=True):
            st.session_state.question = "What is Article 21?"
        if st.button("Explain FIR process", use_container_width=True):
            st.session_state.question = "Explain FIR process"

    with col2:
        if st.button("How to apply for Bail?", use_container_width=True):
            st.session_state.question = "How to apply for Bail?"
        if st.button("Consumer Protection Rights", use_container_width=True):
            st.session_state.question = "Consumer Protection Rights"

    with col3:
        if st.button("Basics of Property Law", use_container_width=True):
            st.session_state.question = "Basics of Property Law"
        if st.button("Filing a Cyber Crime complaint", use_container_width=True):
            st.session_state.question = "Filing a Cyber Crime complaint"

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # CHAT INTERFACE
    st.subheader("🤖 Legal AI Assistant")

    # Render previous messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant":
                copy_button(msg["content"])

    # Determine input value from prompt buttons or manual typing
    prompt_input = st.chat_input("Ask any question regarding Indian legal rights or statutes...")
    
    # Handle pre-filled suggestion click
    if st.session_state.question:
        user_query = st.session_state.question
        st.session_state.question = "" # Reset
    else:
        user_query = prompt_input

    if user_query:
        # User message
        st.session_state.messages.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)

        # AI Assistant message
        with st.chat_message("assistant"):
            with st.spinner("Analyzing Indian Legal Code & Precedents..."):
                response = ask_gemini(user_query)
                st.markdown(response)
                copy_button(response)

        st.session_state.messages.append({"role": "assistant", "content": response})
        st.session_state.questions_count += 1
        st.rerun()

st.markdown('<hr class="section-divider">', unsafe_allow_html=True)