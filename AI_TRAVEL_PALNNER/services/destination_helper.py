"""
Destination Helper Module
Suggests destinations based on travel type and interests if user has no idea.
"""
def suggest_destinations(travel_type, interests=None):
    """
    Returns a list of suggested destinations (mocked for now).
    Args:
        travel_type (str): 'solo', 'friends', 'family'
        interests (str, optional): User interests
    Returns:
        list: List of destination dicts
    """
    base = {
        'solo': [
            {'city': 'Kyoto', 'desc': 'Peaceful, cultural solo travel.'},
            {'city': 'Reykjavik', 'desc': 'Safe, scenic, solo-friendly.'}
        ],
        'friends': [
            {'city': 'Bangkok', 'desc': 'Vibrant nightlife and group fun.'},
            {'city': 'Barcelona', 'desc': 'Beaches and city adventures.'}
        ],
        'family': [
            {'city': 'Orlando', 'desc': 'Theme parks and family resorts.'},
            {'city': 'Copenhagen', 'desc': 'Safe, clean, family-friendly.'}
        ]
    }
    suggestions = base.get(travel_type, [])
    if interests:
        suggestions.append({'city': f'{interests.title()} City', 'desc': f'Great for {interests} lovers.'})
    return suggestions
