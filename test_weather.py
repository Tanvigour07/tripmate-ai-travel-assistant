from app.tools.weather_tool import get_weather_forecast


def test_valid_city_and_season():
    result = get_weather_forecast("Tokyo", "July")

    assert result["city"] == "Tokyo"
    assert result["temperature"] == "25-32°C"
    assert "error" not in result


def test_unknown_city():
    result = get_weather_forecast("Paris", "July")

    assert "error" in result
    assert "Paris" in result["error"]


def test_missing_season():
    result = get_weather_forecast("Bangkok", "January")

    assert "error" in result
    assert "Bangkok" in result["error"]
