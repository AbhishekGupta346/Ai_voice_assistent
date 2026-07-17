import asyncio
import edge_tts
import os

VOICE = "en-US-AriaNeural"

async def _generate(text):
    try:
        communicate = edge_tts.Communicate(text, VOICE)
        await communicate.save("voice.mp3")
    except Exception as e:
        print(f"TTS generation error: {e}")

def speak(text):
    try:
        asyncio.run(_generate(text))
    except RuntimeError:
        # If loop is already running, skip audio generation
        pass