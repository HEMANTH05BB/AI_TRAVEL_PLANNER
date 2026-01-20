"""
Nearby Destination Recommender Module
Suggests alternative or nearby destinations for more options or better deals.
"""
def recommend_nearby_destinations(destination):
    """
    Returns a list of nearby destinations (mocked for now).
    Args:
        destination (str): Main destination city
    Returns:
        list: List of nearby city dicts
    """
    # TODO: Integrate with geo API or LLM
    return [
        {'city': f'Near {destination}', 'distance_km': 50, 'desc': 'Popular nearby getaway.'},
        {'city': f'Alt {destination}', 'distance_km': 120, 'desc': 'Alternative destination with unique charm.'}
    ]
