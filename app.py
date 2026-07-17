import streamlit as st
from ai import ask_gemini
from commands import execute
from tts import speak
from speech import listen
import os

# Check if audio libraries are available
try:
    import speech_recognition
    import pyaudio
    VOICE_AVAILABLE = True
except ImportError:
    VOICE_AVAILABLE = False

st.set_page_config(
    page_title="Nova AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Nova AI Voice Assistant")
st.write("Ask by typing or speaking.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

col1, col2 = st.columns([3, 1])

with col1:
    prompt = st.chat_input("Type your message...")

with col2:
    if VOICE_AVAILABLE:
        voice = st.button("🎤 Speak")
    else:
        st.info("💻 Microphone unavailable")
        voice = False

# Voice input
if voice:
    try:
        with st.spinner("Listening..."):
            prompt = listen()
    except (AttributeError, OSError) as e:
        st.error("🎤 Microphone not available in this environment")
        prompt = None

if prompt:

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    result = execute(prompt)

    if result:
        reply = result
    else:
        with st.spinner("Thinking..."):
            reply = ask_gemini(prompt)

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    with st.chat_message("assistant"):
        st.write(reply)
    
    # Generate audio and play with Streamlit's audio player
    speak(reply)
    if os.path.exists("voice.mp3"):
        with st.expander("🔊 Play Response"):
            st.audio("voice.mp3", autoplay=True)