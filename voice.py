import pyttsx3
import datetime
import wikipedia
import webbrowser
import pywhatkit
import random
import os

engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")
    speak("I am your assistant")

def run():
    greet()

    while True:
        command = input("You (type): ").lower()   # ✅ TEXT INPUT

        if command == "":
            continue

        if "exit" in command:
            speak("Goodbye")
            break

        elif "time" in command:
            speak(datetime.datetime.now().strftime("%H:%M"))

        elif "youtube" in command:
            webbrowser.open("https://youtube.com")

        elif "google" in command:
            webbrowser.open("https://google.com")

        elif "play" in command:
            pywhatkit.playonyt(command)

        elif "who is" in command or "what is" in command:
            try:
                result = wikipedia.summary(command, sentences=2)
                speak(result)
            except:
                webbrowser.open(f"https://www.google.com/search?q={command}")

        elif "joke" in command:
            jokes = [
                "Why do programmers hate bugs? Because debugging is hard.",
                "Why did computer sleep? Too many tabs open."
            ]
            speak(random.choice(jokes))

        elif "notepad" in command:
            os.system("notepad")

        else:
            speak("Searching for that")
            webbrowser.open(f"https://www.google.com/search?q={command}")

run()