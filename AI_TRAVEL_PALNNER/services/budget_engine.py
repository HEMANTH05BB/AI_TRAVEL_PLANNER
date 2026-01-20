"""
Budget Engine Module
Allocates user budget for travel, stay, and activities based on user type and preferences.
"""

def allocate_budget(total_budget, tourism_type):
    """
    Allocates budget based on tourism type.
    Args:
        total_budget (float): Total trip budget
        tourism_type (str): 'solo', 'friends', or 'family'
    Returns:
        dict: Budget breakdown
    """
    # Default allocation
    travel_pct = 0.4
    stay_pct = 0.35
    activities_pct = 0.25

    # Adjust based on tourism type
    if tourism_type == 'family':
        stay_pct += 0.05
        activities_pct -= 0.05
    elif tourism_type == 'friends':
        activities_pct += 0.05
        stay_pct -= 0.05
    elif tourism_type == 'solo':
        travel_pct += 0.05
        stay_pct -= 0.05

    # Ensure percentages sum to 1
    total_pct = travel_pct + stay_pct + activities_pct
    travel_pct /= total_pct
    stay_pct /= total_pct
    activities_pct /= total_pct

    return {
        'travel': round(total_budget * travel_pct, 2),
        'stay': round(total_budget * stay_pct, 2),
        'activities': round(total_budget * activities_pct, 2)
    }

# Example usage
if __name__ == "__main__":
    print(allocate_budget(1000, 'family'))
