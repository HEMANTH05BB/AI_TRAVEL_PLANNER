"""
Weather Service Module
Fetches weather forecast using OpenWeather or mock data.
"""
import random

def get_weather_forecast(destination, dates):
    """
    Returns weather forecast for the trip (mocked if API fails).
    Args:
        destination (str): Destination city
        dates (list): Travel dates
    Returns:
        list: List of weather dicts
    """
    try:
        # TODO: Integrate real API here
        # For now, return mock data
        weather = []
        for d in dates:
            weather.append({
                'date': str(d),
                'forecast': random.choice(['Sunny', 'Cloudy', 'Rainy', 'Partly Cloudy']),
                'high': random.randint(18, 32),
                'low': random.randint(10, 20)
            })
        return weather
    except Exception as e:
        # On error, return fallback
        return [{
            'date': str(dates[0]) if dates else 'N/A',
            'forecast': 'Unknown',
            'high': 0,
            'low': 0,
            'error': str(e)
        }]
