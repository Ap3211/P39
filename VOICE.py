import speech_recognition as sr
import pyttsx3
from datetime import datetime
import random


user_name = None
facts = [
    "Honey never spoils.",
    "Octopuses have three hearts.",
    "Bananas are berries, but strawberries aren't.",
    "A day on Venus is longer than its year.",
    "Sharks existed before trees."
]

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Speak now...")
        try:
            audio = r.listen(source, timeout=5)
            command = r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.WaitTimeoutError:
            speak("No voice detected. Please try again.")
        except sr.UnknownValueError:
            speak("Sorry, I couldn't understand that.")
        except sr.RequestError as e:
            speak(f"API error: {e}")
    return ""

def respond_to_command(command):
    global user_name

    if "hello" in command:
        if user_name:
            speak(f"Hi {user_name}! How can I help you?")
        else:
            speak("Hi there! How can I help you today ?")
    elif "your name" in command:
        speak("I am your Python voice assistant.")
    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
    elif "date" in command:
        today = datetime.now().strftime("%A, %B %d, %Y")
        speak(f"Today is {today}")
    elif "my name is" in command:
        user_name = command.split("my name is")[-1].strip().capitalize()
        speak(f"Nice to meet you, {user_name}!")
    elif "fact" in command:
        speak(random.choice(facts))
    elif "use male voice" in command:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)
        speak("Switched to male voice.")
    elif "use female voice" in command:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[1].id)
        speak("Switched to female voice.")
    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        return False
    else:
        speak(" I'm not sure how to help with that.")
    return True

def main():
    speak("Voice Assistant activated. Say something!")
    while True:
        command = get_audio()
        if command and not respond_to_command(command):
            break

if __name__ == "__main__":
    main()
