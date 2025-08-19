# safety_ai.py
import google.generativeai as genai
import streamlit as st

# Read API key from Streamlit secrets
API_KEY = st.secrets["gemini"]["api_key"]

# Configure Gemini API
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")

def get_safety_advice(scene_description: str) -> str:
    """
    Analyze a video scene description and return safety advice/warnings.
    """
    prompt = f"Analyze this event scene and give safety advice or warnings: {scene_description}"
    response = model.generate_content(prompt)
    return response.text


























