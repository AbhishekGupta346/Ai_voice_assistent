from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

def get_api_key():
    """Get API key from env or Streamlit secrets"""
    global API_KEY
    
    # First check environment variable
    if API_KEY:
        return API_KEY
    
    # Then try Streamlit secrets
    try:
        import streamlit as st
        if hasattr(st, 'secrets') and 'GEMINI_API_KEY' in st.secrets:
            return st.secrets['GEMINI_API_KEY']
    except:
        pass
    
    return None