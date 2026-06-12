import pytest
from api.weather_api import get_weather


@pytest.fixture(scope="session")
def weather_response():
    return get_weather()