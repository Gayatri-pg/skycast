"""Command-line interface."""

from weather.client import get_forecast

def print_forecast(city_name, days):
    print(f"\nForecast for {city_name}")
    print("-" * 44)
    print(f"{'Date':<12}{'Max °C':>9}{'Min °C':>9}{'Rain mm':>10}")
    print("-" * 44)
    for day in days:
        print(
            f"{day['date']:<12}"
            f"{day['temp_max']:>9.1f}"
            f"{day['temp_min']:>9.1f}"
            f"{day['rain_mm']:>10.1f}"
        )


if __name__ == "__main__":
    days = get_forecast(17.0005, 81.8040)
    print_forecast("Hyderabad", days) 