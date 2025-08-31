import os
import sys
import json
import pytest
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))
from src.utils.reader import read_json


# --- SUCCESS CASES ---

def test_read_valid_json(tmp_path):
    file_path = tmp_path / "valid.json"
    data = [{"name": "Alice"}, {"name": "Bob"}]
    file_path.write_text(json.dumps(data), encoding="utf-8")

    result = list(read_json(str(file_path)))

    assert result == data


# --- ERROR CASES ---

def test_invalid_extension(tmp_path):
    file_path = tmp_path / "invalid.txt"
    file_path.write_text("[]", encoding="utf-8")

    with pytest.raises(ValueError, match="must be .json"):
        list(read_json(str(file_path)))


def test_file_not_found():
    with pytest.raises(FileNotFoundError, match="File not found"):
        list(read_json("non_existent.json"))


def test_invalid_json_format(tmp_path):
    file_path = tmp_path / "broken.json"
    file_path.write_text("{invalid json}", encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid JSON format"):
        list(read_json(str(file_path)))
