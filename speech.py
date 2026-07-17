try:
    import speech_recognition as sr
    recognizer = sr.Recognizer()
except ImportError:
    recognizer = None

def listen():
    if recognizer is None:
        return ""

    with sr.Microphone() as source:

        recognizer.adjust_for_ambient_noise(source)

        print("Listening...")

        audio = recognizer.listen(source)

    try:

        text = recognizer.recognize_google(audio)

        print("You :",text)

        return text.lower()

    except:

        return ""