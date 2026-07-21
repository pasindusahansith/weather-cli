# Weather CLI

A command-line tool that fetches current weather conditions for any city in the world. Uses the free [Open-Meteo](https://open-meteo.com/) API — no API key or sign-up required.

## Features
- Look up weather by city name (auto-resolves to coordinates via geocoding)
- Shows temperature, humidity, wind speed, and current conditions
- Supports metric and imperial units
- No API key needed, no rate-limit headaches for personal use
- Zero external dependencies (pure Python standard library)

## Requirements
- Python 3.7+
- Internet connection

## Installation
```bash
git clone https://github.com/yourusername/weather-cli.git
cd weather-cli
```

## Usage

Get weather for a city (metric by default):
```bash
python weather.py "Colombo"
```

Get weather in imperial units:
```bash
python weather.py "New York" --units imperial
```

## Example
```
$ python weather.py "Colombo"

Weather in Colombo, Sri Lanka
----------------------------------------
Condition:    Partly cloudy
Temperature:  29.4°C
Humidity:     78%
Wind speed:   11.2 km/h
```

## How it works
1. The city name is sent to Open-Meteo's geocoding API to resolve latitude/longitude.
2. Those coordinates are used to query the current weather forecast endpoint.
3. Results are parsed and printed in a readable format.

## What I'd improve next
- Add a multi-day forecast option
- Cache recent lookups to reduce API calls
- Add JSON output mode for scripting (`--json`)

## License
MIT
