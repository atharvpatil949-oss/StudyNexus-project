def parse_relative_time(text: str) -> str:
    """Mock parser to demonstrate skill scripts."""
    if "tomorrow at 2 PM" in text.lower():
        return "2026-06-29T14:00:00"
    return text
