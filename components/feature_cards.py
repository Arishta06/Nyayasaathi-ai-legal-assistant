import streamlit as st


def show_feature_cards():
    st.markdown(
    """
    <h2 style="color:black;text-align:center;">
        ✨ Features
    </h2>
    """,
    unsafe_allow_html=True
)

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    with col1:
        st.info(
            """
### 🤖 AI Legal Chatbot
Ask questions about Indian laws and get AI-powered explanations.
"""
        )

    with col2:
        st.info(
            """
### 📄 Document Summarizer
Upload legal PDFs and receive concise summaries.
"""
        )

    with col3:
        st.info(
            """
### 📝 Legal Language Simplifier
Convert complex legal language into simple English.
"""
        )

    with col4:
        st.info(
            """
### 📚 📚 AI Legal Research

Search legal documents using AI-powered retrieval.
"""
        )

    st.divider()