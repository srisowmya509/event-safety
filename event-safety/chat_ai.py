# chat_ai.py
import google.generativeai as genai
import streamlit as st

# Load API key from Streamlit secrets
API_KEY = st.secrets["gemini"]["api_key"]

# Configure Gemini
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

def ask_gemini(scene_description: str, user_message: str) -> str:
    """
    Send a scene description + user question to Gemini and return the AI response.
    """
    prompt = f"Scene Description:\n{scene_description}\n\nQuestion: {user_message}"
    response = model.generate_content(prompt)
    return response.text
