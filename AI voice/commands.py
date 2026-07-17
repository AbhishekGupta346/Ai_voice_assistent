import webbrowser
import os
import datetime

def execute(command):

    if "chrome" in command:
        os.system("start chrome")

    elif "youtube" in command:
        webbrowser.open("https://youtube.com")

    elif "google" in command:
        webbrowser.open("https://google.com")

    elif "time" in command:

        now=datetime.datetime.now()

        return f"The time is {now.strftime('%I:%M %p')}"

    elif "date" in command:

        today=datetime.date.today()

        return str(today)

    return None