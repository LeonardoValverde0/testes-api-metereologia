def test_weather_fields(weather_response):
    data = weather_response.json()

    assert "current_weather" in data

    current = data["current_weather"]

    assert "temperature" in current
    assert "windspeed" in current