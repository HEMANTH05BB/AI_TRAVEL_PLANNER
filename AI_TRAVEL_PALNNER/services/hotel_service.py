"""
Hotel Service Module
Suggests budget-friendly hotels using Amadeus or mock data.
"""
import random

def get_budget_hotels(destination, dates, budget, tourism_type):
    """
    Returns a list of hotel options (mocked if API fails).
    Args:
        destination (str): Destination city
        dates (list): Travel dates
        budget (float): Budget for stay
        tourism_type (str): 'solo', 'friends', 'family'
    Returns:
        list: List of hotel dicts
    """
    try:
        # TODO: Integrate real API here
        # Adjust hotel type based on tourism_type
        hotel_type = {
            'family': 'Comfort Inn',
            'friends': 'Hostel Plus',
            'solo': 'Budget Stay'
        }.get(tourism_type, 'Budget Stay')
        hotels = [
            {
                'name': hotel_type,
                'price_per_night': round(random.uniform(budget * 0.2, budget * 0.4), 2),
                'rating': round(random.uniform(3.5, 4.5), 1),
                'nights': len(dates) if isinstance(dates, list) else 1
            },
            {
                'name': 'EconoLodge',
                'price_per_night': round(random.uniform(budget * 0.2, budget * 0.4), 2),
                'rating': round(random.uniform(3.0, 4.0), 1),
                'nights': len(dates) if isinstance(dates, list) else 1
            }
        ]
        # Filter by budget
        return [h for h in hotels if h['price_per_night'] * h['nights'] <= budget]
    except Exception as e:
        # On error, return fallback
        return [{
            'name': 'Fallback Hotel',
            'price_per_night': budget,
            'rating': 3.0,
            'nights': len(dates) if isinstance(dates, list) else 1,
            'error': str(e)
        }]
