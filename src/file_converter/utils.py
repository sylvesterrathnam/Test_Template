"""
Utility functions for reading and writing JSON and CSV files.
"""

import json
import csv
from typing import List, Dict, Any


def read_json(file_path: str) -> List[Dict[str, Any]]:
    """
    Read a JSON file and return its contents.

    Args:
        file_path: Path to JSON file

    Returns:
        List of dictionaries

    Raises:
        FileNotFoundError: If file does not exist
        json.JSONDecodeError: If file content is invalid JSON
    """
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("JSON file must contain a list of objects")

    return data


def write_json(data: List[Dict[str, Any]], file_path: str) -> None:
    """
    Write data to a JSON file.

    Args:
        data: List of dictionaries
        file_path: Output file path
    """
    if not data:
        raise ValueError("Cannot write empty data to JSON file")

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def read_csv(file_path: str) -> List[Dict[str, Any]]:
    """
    Read a CSV file and return its contents.

    Args:
        file_path: Path to CSV file

    Returns:
        List of dictionaries
    """
    with open(file_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    if not data:
        raise ValueError("CSV file is empty or invalid")

    return data


def write_csv(data: List[Dict[str, Any]], file_path: str) -> None:
    """
    Write data to a CSV file.

    Args:
        data: List of dictionaries
        file_path: Output file path
    """
    if not data:
        raise ValueError("Cannot write empty data to CSV")

    # Ensure all rows have same keys
    keys = data[0].keys()
    for row in data:
        if row.keys() != keys:
            raise ValueError("All rows must have the same fields")

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)
