"""
LLM Service Module
Generates day-wise itinerary using OpenRouter LLM or mock logic.
"""
def generate_itinerary(user_input, budget, flights, hotels, weather):
    """
    Combines all info to generate a structured itinerary (mocked for now).
    Args:
        user_input (dict): User preferences
        budget (dict): Budget breakdown
        flights (list): Flight options
        hotels (list): Hotel options
        weather (list): Weather forecast
    Returns:
        dict: Day-wise itinerary
    """
    # TODO: Integrate OpenRouter LLM API here
    # For now, return mock itinerary
    days = weather if weather else [{'date': 'Day 1'}]
    itinerary = {}
    for i, day in enumerate(days):
        itinerary[day['date']] = {
            'morning': f"Explore local sights. Weather: {day.get('forecast', 'N/A')}",
            'afternoon': "Try local food spots.",
            'evening': "Budget-friendly activity or rest.",
            'food': "Sample affordable local cuisine.",
            'tip': "Book in advance for best prices."
        }
    return itinerary
