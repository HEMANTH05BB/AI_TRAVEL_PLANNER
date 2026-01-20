"""
Local Food Budget AI Module
Suggests affordable local food options and allocates food budget.
"""
def suggest_local_food(destination, budget, days):
    """
    Returns a list of local food suggestions and daily food budget (mocked for now).
    Args:
        destination (str): Destination city
        budget (float): Total food budget
        days (int): Number of days
    Returns:
        dict: { 'daily_budget': float, 'suggestions': list }
    """
    # TODO: Integrate with food/restaurant API or LLM
    suggestions = [
        {'name': 'Street Food Tour', 'cost': 8, 'desc': 'Sample local snacks.'},
        {'name': 'Family Diner', 'cost': 12, 'desc': 'Affordable local meals.'},
        {'name': 'Market Lunch', 'cost': 10, 'desc': 'Eat where locals eat.'}
    ]
    daily_budget = round(budget / max(days, 1), 2)
    return {'daily_budget': daily_budget, 'suggestions': suggestions}
