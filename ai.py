from google import genai
from config import get_api_key

client = None
initialized = False

def ask_gemini(prompt):
    global client, initialized
    
    # Get API key dynamically (checks env and Streamlit secrets)
    api_key = get_api_key()
    
    if not api_key:
        return "❌ API key not configured. Please add GEMINI_API_KEY to Streamlit Secrets (Settings > Secrets)."
    
    # Initialize client only once
    if not initialized:
        try:
            client = genai.Client(api_key=api_key)
            initialized = True
        except Exception as e:
            return f"❌ Failed to initialize API client: {str(e)[:50]}"
    
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-exp",
            contents=prompt
        )
        return response.text

    except Exception as e:
        error_str = str(e)
        return f"❌ Error: {error_str[:100]}"