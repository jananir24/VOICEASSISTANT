import pyttsx3
import time

def set_reminder(reminder_text, delay_seconds=10):
    engine = pyttsx3.init()
    engine.say(f"Okay, I will remind you to {reminder_text} in {delay_seconds} seconds.")
    engine.runAndWait()
    time.sleep(delay_seconds)
    engine.say(f"Reminder: {reminder_text}")
    engine.runAndWait()
