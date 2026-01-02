# agents/explanation_agent.py
def explain_reasoning(customer, product):
    return (
        f"The product '{product}' aligns with your "
        f"{customer.risk_profile} risk appetite and "
        f"financial capacity based on income and savings."
    )
