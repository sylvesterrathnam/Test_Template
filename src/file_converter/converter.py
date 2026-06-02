"""
Conversion engine
"""

from file_converter.utils import read_json, write_json, read_csv, write_csv
from file_converter.validator import validate_data


def json_to_csv(input_file: str, output_file: str) -> None:
    """Convert JSON to CSV."""
    data = read_json(input_file)
    validate_data(data)
    write_csv(data, output_file)


def csv_to_json(input_file: str, output_file: str) -> None:
    """Convert CSV to JSON."""
    data = read_csv(input_file)
    validate_data(data)
    write_json(data, output_file)


def json_to_txt(input_file: str, output_file: str) -> None:
    """Convert JSON to TXT (simple format)."""
    data = read_json(input_file)
    validate_data(data)

    with open(output_file, "w", encoding="utf-8") as f:
        for item in data:
            f.write(str(item) + "\n")


# We are adding some code at the end for testing purpose
# We are adding some code at the end for testing purpose
# We are adding some code at the end for testing purpose
# We are adding some code at the end for testing purpose
