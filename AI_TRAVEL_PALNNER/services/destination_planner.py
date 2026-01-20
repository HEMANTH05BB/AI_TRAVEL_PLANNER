"""
Destination Planner Module
Suggests top activities and must-see places for a given destination.
"""
def plan_destination(destination, interests=None):
    """
    Returns a list of top activities and places (mocked for now).
    Args:
        destination (str): Destination city
        interests (str, optional): User interests
    Returns:
        list: List of activity/place dicts
    """
    # TODO: Integrate with real travel API or LLM
    base = [
        {'name': 'Central Park', 'type': 'park', 'desc': 'Iconic city park.'},
        {'name': 'City Museum', 'type': 'museum', 'desc': 'Local history and art.'},
        {'name': 'Main Street Market', 'type': 'market', 'desc': 'Best for souvenirs and food.'}
    ]
    if interests:
        base.append({'name': f'{interests.title()} Experience', 'type': 'custom', 'desc': f'Personalized for {interests}.'})
    return base
