import os
import json


def write_json(data, path):
    """
    Writes an iterator of dicts to a JSON file.
    Args:
        data (iterable): An iterator of dictionaries to write to the JSON file.
        path (str): The file path where the JSON data will be written.
    """

    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    except (TypeError, ValueError) as e:
        raise ValueError(f"Data is not JSON serializable: {e}")
    except OSError as e:
        raise RuntimeError(f"File write error at {path}: {e}")
    except Exception as e:
        raise RuntimeError(f"Unexpected error writing JSON: {e}")