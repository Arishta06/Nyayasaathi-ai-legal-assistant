# NyayaSaathi — AI Indian Legal Assistant

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/LLM-Gemini%202.5%20Flash-8E75B2?logo=googlegemini&logoColor=white)

**NyayaSaathi** is an AI-powered Indian Legal Assistant built with **Streamlit** and **Google Gemini 2.5 Flash**. It helps users understand complex legal texts, contracts, and notices by breaking down legal terminology into clear summaries and structured insights.

## Key Features
- **Legal Text & Document Analysis:** Simplifies complex legal language and summarizes uploaded legal PDFs.
- **Multi-Page Streamlit Architecture:** Organizes workflows cleanly across dedicated pages and reusable UI components.
- **Modular Backend & Data Layer:** Separates application logic, database/storage handling, and utility helpers for maintainability.
- **Sample Output References:** Includes example output PDFs (`NyayaAI_Answer.pdf`, `NyayaSaathi_Answer.pdf`) to demonstrate generated responses.

## Project Structure
Nyayasaathi-ai-legal-assistant/
├── app.py                  # Main Streamlit application entry point
├── pages/                  # Multi-page Streamlit views
├── components/             # Reusable UI components
├── utils/                  # Helper functions and text/PDF utilities
├── database/               # Database models, queries, or storage logic
├── data/                   # Reference data or sample inputs
├── assets/                 # Static assets (images, icons, styles)
├── NyayaAI_Answer.pdf      # Sample generated output
├── NyayaSaathi_Answer.pdf  # Sample generated output
└── requirements.txt        # Python dependencies

## **Tech Stack**
Language: Python
Web Interface: Streamlit
Generative AI: Google Gemini (gemini-2.5-flash)
Data & Document Handling: Python utility modules, database/storage layer, and sample PDFs

## **Quick Start**
1. **Clone the Repository**
    
    git clone [https://github.com/Arishta06/nyayasaathi-ai-legal-assistant.git](https://github.com/Arishta06/nyayasaathi-ai-legal-assistant.git)
    cd nyayasaathi-ai-legal-assistant
2. **Install Dependencies**
    ```Bash
    pip install -r requirements.txt
3. **Configure Environment Variables**
    Set your Gemini API key before launching the app (e.g., in a .env file or your environment):
    ```Bash
    export GEMINI_API_KEY="your_api_key_here"
4. **Run the Application**
    ```Bash
    streamlit run app.py

## **Disclaimer**
This application is designed to assist with understanding and summarizing legal texts for informational and educational purposes and does not constitute formal legal advice.

Developed by Arishta Jaiswal (Arishta06) as part of an AI and Python application portfolio.
