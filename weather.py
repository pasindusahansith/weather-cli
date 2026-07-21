#!/usr/bin/env python3
"""
Weather CLI — fetches current weather for any city using free public APIs
(Open-Meteo for weather data, Open-Meteo Geocoding for city lookup).
No API key required.

Usage:
    python weather.py "Colombo"
    python weather.py "New York" --units imperial
"""

import argparse
import sys
import urllib.request
import urllib.parse
import json

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow fall",
    73: "Moderate snow fall",
    75: "Heavy snow fall",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def fetch_json(url):
    with urllib.request.urlopen(url, timeout=10) as response:
        return json.loads(response.read().decode())


def geocode_city(city_name):
    params = urllib.parse.urlencode({"name": city_name, "count": 1})
    url = f"{GEOCODE_URL}?{params}"
    data = fetch_json(url)

    results = data.get("results")
    if not results:
        return None

    place = results[0]
    return {
        "name": place["name"],
        "country": place.get("country", ""),
        "latitude": place["latitude"],
        "longitude": place["longitude"],
    }


def get_weather(lat, lon, units="metric"):
    temp_unit = "fahrenheit" if units == "imperial" else "celsius"
    wind_unit = "mph" if units == "imperial" else "kmh"

    params = urllib.parse.urlencode({
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
        "temperature_unit": temp_unit,
        "wind_speed_unit": wind_unit,
    })
    url = f"{WEATHER_URL}?{params}"
    data = fetch_json(url)
    return data.get("current", {})


def main():
    parser = argparse.ArgumentParser(description="Get current weather for any city.")
    parser.add_argument("city", type=str, help="City name, e.g. 'Colombo' or 'New York'")
    parser.add_argument("--units", choices=["metric", "imperial"], default="metric",
                         help="Units for temperature and wind speed (default: metric)")

    args = parser.parse_args()

    try:
        location = geocode_city(args.city)
    except Exception as e:
        print(f"✗ Error looking up city: {e}")
        sys.exit(1)

    if not location:
        print(f"✗ Could not find a city named '{args.city}'")
        sys.exit(1)

    try:
        weather = get_weather(location["latitude"], location["longitude"], args.units)
    except Exception as e:
        print(f"✗ Error fetching weather: {e}")
        sys.exit(1)

    temp_symbol = "°F" if args.units == "imperial" else "°C"
    wind_symbol = "mph" if args.units == "imperial" else "km/h"
    condition = WEATHER_CODES.get(weather.get("weather_code"), "Unknown")

    print(f"\nWeather in {location['name']}, {location['country']}")
    print("-" * 40)
    print(f"Condition:    {condition}")
    print(f"Temperature:  {weather.get('temperature_2m')}{temp_symbol}")
    print(f"Humidity:     {weather.get('relative_humidity_2m')}%")
    print(f"Wind speed:   {weather.get('wind_speed_10m')} {wind_symbol}")
    print()


if __name__ == "__main__":
    main()
