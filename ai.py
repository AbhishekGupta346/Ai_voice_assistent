from groq import Groq
from config import API_KEY
import os

# Ensure API key is available
if not API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. Please set it in Streamlit Secrets "
        "(Settings > Secrets) or in your .env file locally."
    )

client = Groq(api_key=API_KEY)

def ask_gemini(prompt):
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