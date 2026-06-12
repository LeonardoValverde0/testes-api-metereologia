def test_temperature_consistency(weather_response):
    data = weather_response.json()

    temp = data["current_weather"]["temperature"]

    assert -50 <= temp <= 60