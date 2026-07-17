from groq import Groq
from config import get_api_key

client = None
initialized = False

def ask_gemini(prompt):
    global client, initialized
    
    # Get API key dynamically (checks env and Streamlit secrets)
    api_key = get_api_key()
    
    if not api_key:
        return "❌ API key not configured. Please add GROQ_API_KEY to Streamlit Secrets (Settings > Secrets)."
    
    # Initialize client only once
    if not initialized:
        try:
            client = Groq(api_key=api_key)
            initialized = True
        except Exception as e:
            return f"❌ Failed to initialize API client: {str(e)[:50]}"
    
    try:
        message = client.chat.completions.create(
            model="mixtral-8x7b-32768",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=1024,
        )
        return message.choices[0].message.content

    except Exception as e:
        error_str = str(e)
        return f"❌ Error: {error_str[:100]}"