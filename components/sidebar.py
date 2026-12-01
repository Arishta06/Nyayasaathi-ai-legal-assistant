import streamlit as st

def show_sidebar():
    # Hide standard Streamlit duplicate menu at the top
    st.markdown(
        """
        <style>
            [data-testid="stSidebarNav"] {
                display: none !important;
            }
        </style>
        """,
        unsafe_allow_html=True
    )

    # Initialize State Variables
    if "questions_count" not in st.session_state:
        st.session_state.questions_count = 0
    if "summary_count" not in st.session_state:
        st.session_state.summary_count = 0
    if "simplify_count" not in st.session_state:
        st.session_state.simplify_count = 0
    if "theme" not in st.session_state:
        st.session_state.theme = "Dark"
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "username" not in st.session_state:
        st.session_state.username = ""

    with st.sidebar:
        # Branding
        st.markdown("## ⚖️ **NyayaSaathi**")
        st.caption("AI-Powered Indian Legal Assistant")
        st.divider()

        # Primary Navigation (Single Clean Module List)
        st.markdown("### 📂 **Modules**")
        st.page_link("app.py", label="AI Legal Chatbot", icon="🤖")
        st.page_link("pages/legal_summarizer.py", label="Legal Summarizer", icon="📄")
        st.page_link("pages/legal_simplifier.py", label="Legal Simplifier", icon="📝")
        st.page_link("pages/legal_search.py", label="Legal Search", icon="🔍")
        st.page_link("pages/about.py", label="About", icon="ℹ️")

        st.divider()

        # Theme Switcher
        st.markdown("### 🎨 **Theme**")
        theme_choice = st.radio(
            "Select Theme",
            options=["Dark", "Light"],
            index=0 if st.session_state.theme == "Dark" else 1,
            key="sidebar_theme_radio",
            label_visibility="collapsed"
        )
        if theme_choice != st.session_state.theme:
            st.session_state.theme = theme_choice
            st.rerun()

        st.divider()

        # Analytics / Metrics
        st.markdown("### 📊 **Statistics**")
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Questions", st.session_state.questions_count)
            st.metric("Simplified", st.session_state.simplify_count)
        with col_b:
            st.metric("Summaries", st.session_state.summary_count)

        st.divider()

        # User Auth Status
        if st.session_state.logged_in:
            st.markdown(f"👤 **{st.session_state.username}**")
            if st.button("🚪 Logout", use_container_width=True, key="btn_logout"):
                st.session_state.logged_in = False
                st.session_state.username = ""
                st.rerun()
            st.divider()

        st.caption("NyayaSaathi v1.0.0")