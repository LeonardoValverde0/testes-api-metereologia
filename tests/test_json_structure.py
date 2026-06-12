def test_json_structure(weather_response):
    data = weather_response.json()

    assert isinstance(data, dict)

    required_fields = [
        "latitude",
        "longitude",
        "current_weather"
    ]

    for field in required_fields:
        assert field in data