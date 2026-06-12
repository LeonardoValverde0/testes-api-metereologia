def test_coordinates(weather_response):
    data = weather_response.json()

    assert "latitude" in data
    assert "longitude" in data

    assert isinstance(data["latitude"], float)
    assert isinstance(data["longitude"], float)