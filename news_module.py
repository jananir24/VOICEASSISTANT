import requests
import pyttsx3

def get_news():
    engine = pyttsx3.init()
    api_key = "8e43d6d7a0994e93999d8dfa88d94548"  # Replace this with your actual API key
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}"

    try:
        response = requests.get(url, timeout=10).json()
        articles = response.get("articles", [])[:5]
        if not articles:
            engine.say("Sorry, I couldn't find any news right now.")
        else:
            engine.say("Here are the top news headlines.")
            for i, article in enumerate(articles, start=1):
                engine.say(f"{i}. {article['title']}")
        engine.runAndWait()

    except requests.exceptions.RequestException:
        engine.say("Unable to connect to the news service.")
        engine.runAndWait()


