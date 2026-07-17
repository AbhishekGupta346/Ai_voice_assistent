from google import genai
from config import API_KEY
import time

client = genai.Client(api_key=API_KEY)

def ask_gemini(prompt, retries=1):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )
        return response.text

    except Exception as e:
        error_str = str(e)
        
        # Check if it's a quota exceeded error
        if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
            if retries > 0:
                # Extract retry delay if available
                import re
                match = re.search(r'retry in (\d+\.?\d*)', error_str)
                wait_time = float(match.group(1)) if match else 8
                
                return f"⏳ API quota exceeded. Please wait {int(wait_time)} seconds before retrying, or upgrade your plan at https://aistudio.google.com"
            else:
                return "❌ API quota exceeded. Please upgrade to a paid plan or try tomorrow."
        
        return f"❌ Error: {error_str[:100]}"