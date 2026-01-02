from rag.policy_loader import load_policies

# Load policies once
POLICIES = load_policies()

def retrieve_relevant_policies(goal: str):
    """
    Internal policy matcher based on customer goal.
    """
    goal = goal.lower()
    matched = []

    keyword_map = {
        "mutual": ["mutual fund", "sip", "equity"],
        "insurance": ["insurance", "health", "life", "term"],
        "deposit": ["fd", "rd", "fixed deposit", "recurring"],
        "savings": ["savings", "liquid"],
        "etf": ["etf", "exchange traded"],
        "government": ["gsec", "bond", "fixed income"]
    }

    for policy in POLICIES:
        for keywords in keyword_map.values():
            if any(k in goal for k in keywords):
                if any(k in policy["content"] for k in keywords):
                    matched.append(policy)

    return matched


# ----------------------------------------------------
# 🔒 BACKWARD COMPATIBILITY (IMPORTANT)
# ----------------------------------------------------
def retrieve_context(goal: str):
    """
    Wrapper to keep existing code unchanged.
    """
    return retrieve_relevant_policies(goal)
