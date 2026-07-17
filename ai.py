from groq import Groq
from config import API_KEY

client = None

def _initialize_client():
    global client
    if not API_KEY:
        return False
    try:
        client = Groq(api_key=API_KEY)
        return True
    except:
        return False

def ask_gemini(prompt):
    if not API_KEY:
        return "❌ API key not configured. Please add GROQ_API_KEY to Streamlit Secrets (Settings > Secrets)."
    
    if not client:
        if not _initialize_client():
            return "❌ Failed to initialize API client."
    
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