from typing import List, Dict, Any


def validate_data(data: List[Dict[str, Any]]) -> bool:
    """Ensure all items are dictionaries with same keys."""
    if not isinstance(data, list):
        raise TypeError("Data must be a list")

    if not data:
        raise ValueError("Data cannot be empty")

    keys = data[0].keys()

    for item in data:
        if not isinstance(item, dict):
            raise TypeError("Each item must be a dictionary")
        if item.keys() != keys:
            raise ValueError("All records must have the same keys")

    return True
