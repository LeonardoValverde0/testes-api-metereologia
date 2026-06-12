def test_status_code(weather_response):
    assert weather_response.status_code == 200