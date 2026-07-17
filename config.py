from dotenv import load_dotenv
import os

load_dotenv()

# Try to get from environment or Streamlit secrets
API_KEY = os.getenv("GROQ_API_KEY")

# If not found in env, try Streamlit secrets
if not API_KEY:
    try:
        import streamlit as st
        API_KEY = st.secrets.get("GROQ_API_KEY")
    except:
        pass