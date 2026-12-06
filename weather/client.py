"""Fetch daily weather forecasts from the Open-Meteo API."""

import httpx

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def get_forecast(latitude, longitude):
    """Return a list of daily forecasts for one location."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "auto",
    }
    response = httpx.get(FORECAST_URL, params=params, timeout=10)
    response.raise_for_status()
    daily = response.json()["daily"]

    days = []
    for i in range(len(daily["time"])):
        days.append(
            {
                "date": daily["time"][i],
                "temp_max": daily["temperature_2m_max"][i],
                "temp_min": daily["temperature_2m_min"][i],
                "rain_mm": daily["precipitation_sum"][i],
            }
        )
    return days


if __name__ == "__main__":
    for day in get_forecast(17.385, 78.4867):
        print(day)

async def get_forecast_async(client, latitude, longitude):
    """Async version of get_forecast. Takes a shared httpx.AsyncClient."""
    response = await client.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": latitude,
            "longitude": longitude,
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
            "timezone": "auto",
        },
    )
    response.raise_for_status()
    daily = response.json()["daily"]

    days = []
    for i in range(len(daily["time"])):
        day = {
            "date": daily["time"][i],
            "temp_max": daily["temperature_2m_max"][i],
            "temp_min": daily["temperature_2m_min"][i],
            "rain_mm": daily["precipitation_sum"][i],
        }
        days.append(day)

    return days