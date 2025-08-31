import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("LOCATIONIQ_API_KEY")
BASE_URL = "https://us1.locationiq.com/v1/search"


def get_structured_address(partial_address):
    """
    Given a partial address, returns the full structured address using LocationIQ API.
    """

    if not partial_address or not partial_address.strip():
        return {
            "full_address": None,
            "latitude": None,
            "longitude": None
        }

    params = {
        "key": API_KEY,
        "q": partial_address,
        "format": "json"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()  # raises HTTPError for 4xx/5xx

        list_response = response.json()

        if not list_response or not isinstance(list_response, list):
            return {
                "full_address": None,
                "latitude": None,
                "longitude": None
            }

        dict_first_address = list_response[0]

        return {
            "full_address": dict_first_address.get("display_name"),
            "latitude": dict_first_address.get("lat"),
            "longitude": dict_first_address.get("lon")
        }

    except (requests.exceptions.RequestException, requests.exceptions.HTTPError, ValueError, KeyError) as e:
        raise Exception(f"Geocoding error for address '{partial_address}': {e}")
