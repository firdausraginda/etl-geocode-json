import os
import sys
import requests
import pytest
from unittest.mock import patch, MagicMock
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))
from src.integrations.geocode_util import get_structured_address

# Mock constants
API_KEY = "fake_key"
BASE_URL = "http://fake-url.com"


# --- SUCCESS CASES ---

@patch("src.integrations.geocode_util.requests.get")
def test_successful_geocode(mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = [
        {"display_name": "Jakarta, Indonesia", "lat": "-6.2000", "lon": "106.8167"}
    ]
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = get_structured_address("Jakarta")

    assert result["full_address"] == "Jakarta, Indonesia"
    assert result["latitude"] == "-6.2000"
    assert result["longitude"] == "106.8167"
    mock_get.assert_called_once()


def test_returns_none_for_empty_address():
    result = get_structured_address("")
    assert result == {"full_address": None, "latitude": None, "longitude": None}

    result = get_structured_address(None)
    assert result == {"full_address": None, "latitude": None, "longitude": None}


@patch("src.integrations.geocode_util.requests.get")
def test_no_results_returned(mock_get):
    mock_response = MagicMock()
    mock_response.json.return_value = []  # Empty list
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = get_structured_address("Unknown Place")

    assert result == {"full_address": None, "latitude": None, "longitude": None}


# --- ERROR CASES ---

@patch("src.integrations.geocode_util.requests.get")
def test_http_error(mock_get):
    mock_get.side_effect = requests.exceptions.HTTPError("HTTP 500 error")

    with pytest.raises(Exception, match="Geocoding error for address 'Bandung'"):
        get_structured_address("Bandung")


@patch("src.integrations.geocode_util.requests.get")
def test_timeout_error(mock_get):
    mock_get.side_effect = requests.exceptions.Timeout("Request timed out")

    with pytest.raises(Exception, match="Geocoding error for address 'Surabaya'"):
        get_structured_address("Surabaya")