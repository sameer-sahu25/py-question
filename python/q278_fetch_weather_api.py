"""
Question 278 (Easy)
Fetch current weather for a city from a weather API.

Solution for Python Logic-Building Question Bank

requires requests: pip install requests

The API key is read from an environment variable (OPENWEATHER_API_KEY),
never hard-coded, so it is safe to keep in source control.
"""

import os
import requests

API_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather(city, api_key=None):
    """Return the parsed JSON weather data for a city, or raise on error."""
    api_key = api_key or os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        raise RuntimeError(
            "No API key found. Set the OPENWEATHER_API_KEY environment variable."
        )

    params = {"q": city, "appid": api_key, "units": "metric"}
    # Timeout keeps the program from hanging forever if the network stalls.
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()  # turn HTTP errors into exceptions
    return response.json()


def main():
    city = "London"
    try:
        data = fetch_weather(city)
    except Exception as exc:
        # Friendly message instead of a raw traceback.
        print(f"Could not fetch weather for {city}: {exc}")
        return

    print(f"City: {data.get('name')}")
    print(f"Temperature: {data['main']['temp']} C")
    print(f"Description: {data['weather'][0]['description']}")


if __name__ == "__main__":
    main()
