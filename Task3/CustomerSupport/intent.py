def detect_intent(query: str) -> str:
    query = query.lower()
    if "order" in query and "#" in query:
        return "order_status"
    return "unknown"
