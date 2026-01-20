"""
Flight Service Module
Fetches cheapest available flights using Amadeus/Aviationstack or mock data.
"""
import random

def get_cheapest_flights(source, destination, dates, budget):
    """
    Returns a list of cheapest flight options (mocked if API fails).
    Args:
        source (str): Source city
        destination (str): Destination city
        dates (list): Travel dates
        budget (float): Budget for travel
    Returns:
        list: List of flight dicts
    """
    try:
        # TODO: Integrate real API here
        # For now, return mock data
        flights = [
            {
                'airline': 'BudgetAir',
                'cost': round(random.uniform(budget * 0.3, budget * 0.5), 2),
                'departure': f"{dates[0]} 08:00",
                'arrival': f"{dates[0]} 12:00",
                'duration': '4h',
            },
            {
                'airline': 'CheapWings',
                'cost': round(random.uniform(budget * 0.3, budget * 0.5), 2),
                'departure': f"{dates[0]} 15:00",
                'arrival': f"{dates[0]} 19:00",
                'duration': '4h',
            }
        ]
        # Filter by budget
        return [f for f in flights if f['cost'] <= budget]
    except Exception as e:
        # On error, return fallback
        return [{
            'airline': 'FallbackAir',
            'cost': budget,
            'departure': f"{dates[0]} 09:00",
            'arrival': f"{dates[0]} 13:00",
            'duration': '4h',
            'error': str(e)
        }]
