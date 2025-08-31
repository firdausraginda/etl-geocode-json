import os
import sys
import json
import pytest
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))
from src.utils.writer import write_json


# --- SUCCESS CASES ---

def test_write_valid_json(tmp_path):
    file_path = tmp_path / "output.json"
    data = [{"name": "Alice"}, {"name": "Bob"}]

    write_json(data, str(file_path))

    # verify file exists and content is correct
    assert file_path.exists()
    with open(file_path, "r", encoding="utf-8") as f:
        content = json.load(f)
    assert content == data


# --- ERROR CASES ---

def test_data_not_serializable(tmp_path):
    file_path = tmp_path / "output.json"
    data = { "bad": set([1, 2, 3]) }  # set is not JSON serializable

    with pytest.raises(ValueError, match="Data is not JSON serializable"):
        write_json(data, str(file_path))


def test_unexpected_error(monkeypatch, tmp_path):
    file_path = tmp_path / "output.json"
    data = [{"name": "Bob"}]

    def mock_json_dump(*args, **kwargs):
        raise Exception("Unknown error")

    monkeypatch.setattr("json.dump", mock_json_dump)

    with pytest.raises(RuntimeError, match="Unexpected error writing JSON"):
        write_json(data, str(file_path))
