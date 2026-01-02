# agents/profiler.py
def profile_customer(customer):
    return (
        f"Age: {customer.age}, "
        f"Income: ₹{customer.income}, "
        f"Savings: ₹{customer.savings}, "
        f"Risk Profile: {customer.risk_profile}"
    )
