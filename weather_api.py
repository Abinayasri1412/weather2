import requests
import os

API_KEY = os.getenv("OPENWEATHER_API_KEY", "03cb5a4d0f2e6fe64268bb64ff10651b")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def fetch_weather(location):
    params = {
        "q": location,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        return round(data["main"]["temp"], 2)
    else:
        return None
