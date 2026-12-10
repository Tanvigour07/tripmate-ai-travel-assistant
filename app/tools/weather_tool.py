from datetime import datetime


WEATHER_DATA = {
    "Tokyo": {
        "summer": {
            "temperature": "25-32°C",
            "condition": "Hot and humid",
            "rain_chance": "Moderate"
        },
        "winter": {
            "temperature": "2-10°C",
            "condition": "Cold",
            "rain_chance": "Low"
        }
    },
    "Bangkok": {
        "summer": {
            "temperature": "28-36°C",
            "condition": "Hot and humid",
            "rain_chance": "High"
        }
    },
    "Barcelona": {
        "summer": {
            "temperature": "24-30°C",
            "condition": "Warm and sunny",
            "rain_chance": "Low"
        }
    },
    "Reykjavik": {
        "summer": {
            "temperature": "8-15°C",
            "condition": "Cool and windy",
            "rain_chance": "Moderate"
        }
    }
}


def get_weather_forecast(city: str, date_or_month: str) -> dict:
    city_data = WEATHER_DATA.get(city)

    if not city_data:
        return {"error": f"Weather data unavailable for {city}"}

    season = date_or_month.lower()

    if season in ("june", "july", "august", "summer"):
        season = "summer"
    elif season in ("december", "january", "february", "winter"):
        season = "winter"

    forecast = city_data.get(season)

    if not forecast:
        return {"error": f"Weather data unavailable for {city} in {date_or_month}"}

    return {
        "city": city,
        "period": date_or_month,
        "source": "Mock assessment dataset",
        **forecast
    }
