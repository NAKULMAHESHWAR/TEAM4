# agents/suitability_agent.py
def suggest_product(customer):
    if customer.risk_profile == "Low":
        return "Fixed Deposit"
    elif customer.risk_profile == "Medium":
        return "Balanced Mutual Fund"
    return "Equity Mutual Fund"
