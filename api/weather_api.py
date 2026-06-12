import requests

BASE_URL = "https://api.open-meteo.com/v1/forecast"


def get_weather(latitude=-23.5505, longitude=-46.6333):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": "true"
    }

    return requests.get(BASE_URL, params=params)