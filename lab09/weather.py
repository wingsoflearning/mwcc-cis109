#!/usr/bin/env python3
import argparse
import sys
import requests

def get_coordinates(location_str):
    """Retrieves lat/lon coordinates from the Nominatim (OpenStreetMap) REST API."""
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": location_str,
        "format": "json",
        "limit": 1
    }
    headers = {"User-Agent": "MWCC-wales"}
    
    try:
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        if not data:
            print(f"Error: Location '{location_str}' not found.")
            sys.exit(1)
            
        return data[0]["lat"], data[0]["lon"]
    except requests.RequestException as e:
        print(f"HTTP Error connecting to coordinate service: {e}")
        sys.exit(1)

def get_noaa_endpoint(lat, lon):
    """Retrieves the specific NOAA forecast endpoint URL using coordinates."""
    url = f"https://api.weather.gov/points/{lat},{lon}"
    headers = {"User-Agent": "MWCC-wales"}
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        forecast_url = data["properties"]["forecast"]
        return forecast_url
    except (requests.RequestException, KeyError) as e:
        print(f"HTTP Error retrieving NOAA metadata point: {e}")
        sys.exit(1)

def get_noaa_forecast(url):
    """Retrieves the weather forecast timeline from the given NOAA URL."""
    headers = {"User-Agent": "MWCC-wales"}
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"HTTP Error retrieving NOAA forecast: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Command-line Driven Weather App (NOAA Service)")
    parser.add_argument("-l", "--location", required=True, help="City, State string format")
    
    # Mutually exclusive formatting modes
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-d", "--detailed", action="store_true", help="Show current detailed forecast")
    group.add_argument("-w", "--week", action="store_true", help="Show short forecast for the week")
    group.add_argument("-a", "--average", action="store_true", help="Compile and calculate average temperature")

    args = parser.parse_args()

    # Step-by-step pipeline execution
    lat, lon = get_coordinates(args.location)
    forecast_url = get_noaa_endpoint(lat, lon)
    forecast_data = get_noaa_forecast(forecast_url)
    
    try:
        periods = forecast_data["properties"]["periods"]
        if not periods:
            print("No forecast periods available.")
            sys.exit(1)
    except KeyError:
        print("Invalid forecast structure received.")
        sys.exit(1)

    current_period = periods[0]

    # Handle formatting options
    if args.detailed:
        print(f"\n=== Detailed Forecast for {args.location} ===")
        print(f"Period: {current_period['name']}")
        print(f"Temperature: {current_period['temperature']}°{current_period['temperatureUnit']}")
        print(f"Forecast: {current_period['detailedForecast']}\n")
        
    elif args.week:
        print(f"\n=== Weekly Forecast Overview for {args.location} ===")
        for period in periods:
            print(f"{period['name']:<20} | {period['temperature']}°{period['temperatureUnit']} | {period['shortForecast']}")
        print()
        
    elif args.average:
        temperatures = [period["temperature"] for period in periods]
        avg_temp = sum(temperatures) / len(temperatures)
        print(f"\n=== Forecast Statistics for {args.location} ===")
        print(f"Analyzed Periods: {len(temperatures)}")
        print(f"Calculated Average Forecasted Temperature: {avg_temp:.2f}°{current_period['temperatureUnit']}\n")
        
    else:
        # Default behavior
        print(f"\n=== Current Weather Overview for {args.location} ===")
        print(f"Period: {current_period['name']}")
        print(f"Temperature: {current_period['temperature']}°{current_period['temperatureUnit']}")
        print(f"Condition: {current_period['shortForecast']}\n")

if __name__ == "__main__":
    main()