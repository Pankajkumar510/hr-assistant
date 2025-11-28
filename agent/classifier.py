def classify_intent(text: str) -> str:
    t = text.lower()
    if any(k in t for k in ["apply", "leave from", "from", "to"]):
        return "leave_request"
    if "balance" in t:
        return "leave_balance"
    return "policy_question"
