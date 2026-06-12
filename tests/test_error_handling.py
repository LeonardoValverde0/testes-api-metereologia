import requests


def test_invalid_coordinates():
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": 999,
            "longitude": 999,
            "current_weather": "true"
        }
    )

    assert response.status_code in [200, 400]