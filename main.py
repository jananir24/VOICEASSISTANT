# ===============================================================
# main.py — Smart Voice Assistant
# ---------------------------------------------------------------
# Features:
# 🎤 Listens to your voice
# ☁️ Answers weather queries
# 📰 Reads daily news
# ⏰ Sets reminders
# 🧠 Responds to “exit” or “stop” commands
# ---------------------------------------------------------------
# Author: Janani R
# ===============================================================

import speech_recognition as sr
import pyttsx3
import datetime
import time

# (Optional) Import your modules if you created them:
# from weather_module import get_weather
# from news_module import get_news
# from reminder_module import set_reminder

# ===============================================================
# INITIAL SETUP
# ===============================================================
engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    """Convert text into speech."""
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

# ===============================================================
# LISTEN FUNCTION — with Timeout and Error Handling
# ===============================================================
def listen():
    """Listen to user speech and convert it to text."""
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            # waits 5 sec for start, max 7 sec speech
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
            query = recognizer.recognize_google(audio).lower()
            print(f"You said: {query}\n")
            return query
        except sr.WaitTimeoutError:
            print("⏳ No speech detected (timeout).")
            return ""
        except sr.UnknownValueError:
            speak("Sorry, I did not understand.")
            return ""
        except sr.RequestError:
            speak("Network error. Please check your internet connection.")
            return ""

# ===============================================================
# MAIN RESPONSE HANDLER
# ===============================================================
def process_command(query):
    """Understand user command and respond."""
    # WEATHER
    if "weather" in query:
        speak("Checking today's weather...")  
        # Example placeholder response
        # You can replace with: result = get_weather("Chennai")
        speak("The current temperature in Chennai is 30 degrees Celsius with clear skies.")

    # NEWS
    elif "news" in query:
        speak("Here are today's top news headlines...")
        # Example placeholder — replace with: get_news()
        speak("1. Global markets are rising. 2. Tech companies announce new AI projects.")

    # REMINDER
    elif "reminder" in query:
        speak("Please tell me what I should remind you about.")
        reminder_text = listen()
        if reminder_text:
            speak(f"Reminder set for: {reminder_text}")
            # set_reminder(reminder_text)
        else:
            speak("No reminder text detected.")

    # TIME
    elif "time" in query:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")

    # EXIT
    elif "exit" in query or "stop" in query or "quit" in query:
        speak("Goodbye! Have a great day.")
        return False

    # UNKNOWN
    else:
        speak("I'm not sure how to help with that.")
    return True

# ===============================================================
# MAIN LOOP
# ===============================================================
def main():
    speak("Hello! I'm your personal voice assistant. How can I help you?")
    running = True

    while running:
        query = listen()
        if query:
            running = process_command(query)
        else:
            # If no speech detected, keep listening
            print("Waiting for next command...\n")
            time.sleep(1)

# ===============================================================
# RUN PROGRAM
# ===============================================================
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        speak("Program stopped manually.")


