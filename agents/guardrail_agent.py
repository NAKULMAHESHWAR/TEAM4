# agents/guardrail_agent.py
def risk_flags(customer, product):
    flags = []
    if customer.risk_profile == "Low" and "Equity" in product:
        flags.append("High risk product for low-risk customer")
    if customer.age > 55 and "Equity" in product:
        flags.append("Senior citizen exposure risk")
    return flags
