import os
import json


def read_json(path):
    """
    Reads JSON files from a specified directory and yields each record.
    Args:
        path (str): The directory containing JSON files.
    Yields:
        dict: Each record from the JSON files.
    """

    if not path.endswith(".json"):
        raise ValueError(f"Invalid path (must be .json): {path}")

    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")

    try:
        with open(path, "r", encoding="utf-8") as f:
            records = json.load(f)
            if not isinstance(records, list):
                raise ValueError(f"Expected list of records in JSON, got {type(records).__name__}")

            for record in records:
                yield record

    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON format in {path}: {e}")
    except Exception as e:
        raise RuntimeError(f"Unexpected error reading {path}: {e}")
