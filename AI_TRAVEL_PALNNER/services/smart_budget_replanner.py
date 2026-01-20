"""
Smart Budget Re-Planner Module
Dynamically reallocates budget if user wants to adjust priorities or if costs change.
"""
def smart_replan_budget(budget_breakdown, user_priority, actual_costs=None):
    """
    Recalculates budget allocation based on user priorities and actual costs.
    Args:
        budget_breakdown (dict): Current budget allocation
        user_priority (str): 'travel', 'stay', or 'activities'
        actual_costs (dict, optional): Actual costs for each category
    Returns:
        dict: New budget allocation
    """
    # If actual costs provided, adjust remaining budget
    if actual_costs:
        total_spent = sum(actual_costs.values())
        remaining = sum(budget_breakdown.values()) - total_spent
        # Reallocate remaining budget based on new priority
        if remaining > 0:
            # Give more to the priority category
            for k in budget_breakdown:
                if k == user_priority:
                    budget_breakdown[k] += remaining * 0.7
                else:
                    budget_breakdown[k] += remaining * 0.15
    else:
        # No actual costs, just boost priority
        boost = 0.1 * sum(budget_breakdown.values())
        for k in budget_breakdown:
            if k == user_priority:
                budget_breakdown[k] += boost
            else:
                budget_breakdown[k] -= boost / 2
    # Ensure no negative values
    for k in budget_breakdown:
        budget_breakdown[k] = max(0, round(budget_breakdown[k], 2))
    return budget_breakdown
