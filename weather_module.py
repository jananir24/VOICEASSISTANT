import requests
import pyttsx3

def get_weather(city="Chennai"):
    engine = pyttsx3.init()
    api_key = "79b7bcc1861c7d884ef3da22a726f4ff"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url, timeout=10).json()
        if response.get("cod") != 200:
            engine.say("Sorry, I couldn't fetch the weather.")
        else:
            temp = response["main"]["temp"]
            desc = response["weather"][0]["description"]
            engine.say(f"The temperature in {city} is {temp} degrees Celsius with {desc}.")
        engine.runAndWait()
    except requests.exceptions.RequestException:
        engine.say("Unable to connect to weather service.")
        engine.runAndWait()


