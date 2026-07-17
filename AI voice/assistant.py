from speech import listen
from tts import speak
from ai import ask_gemini
from commands import execute

def start():

    speak("Hello, I am Nova. How can I help you?")

    while True:

        query = listen()

        if query=="":

            continue

        if "exit" in query:

            speak("Goodbye.")

            break

        result=execute(query)

        if result:

            speak(result)

            continue

        answer=ask_gemini(query)

        speak(answer)