"""Core logic: fetch forecasts for many cities concurrently."""

import asyncio
import httpx
import time

from weather.client import get_forecast_async

CITIES = {
    "Hyderabad": (17.3850, 78.4867),
    "Rajahmundry": (17.0005, 81.8040),
    "Chennai": (13.0827, 80.2707),
    "Mumbai": (19.0760, 72.8777),
    "Delhi": (28.6139, 77.2090),
}

async def get_all_forecasts():
    """Fetch forecasts for every city at the same time."""
    async with httpx.AsyncClient() as client:     # httpx.AsyncClient() handles asynchronomous http requests
        tasks = []
        for name, (lat, lon) in CITIES.items():  # CITIES.items - to access keys and values in cities
            tasks.append(get_forecast_async(client, lat, lon))

        results = await asyncio.gather(*tasks)   # *- unpacks tasks i.e task1,task2,task3...

    forecasts = {}
    names = list(CITIES.keys())
    for i in range(len(names)):
        forecasts[names[i]] = results[i]
    return forecasts


if __name__ == "__main__":
    start = time.perf_counter()
    forecasts = asyncio.run(get_all_forecasts())
    elapsed = time.perf_counter() - start

    for city, days in forecasts.items():
        print(city, "->", days[0])
    print(f"\nFetched {len(forecasts)} cities in {elapsed:.2f} seconds")
