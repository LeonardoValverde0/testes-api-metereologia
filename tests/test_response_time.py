def test_response_time(weather_response):
    assert weather_response.elapsed.total_seconds() < 2