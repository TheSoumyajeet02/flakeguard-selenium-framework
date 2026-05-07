import requests
from Utilities.config_reader import get_config

def get_token():
    base_url = get_config("API_base_url")

    payload = {
        "username" : "tomsmith",
        "password" : "SuperSecretPassword!"
    }

    response = requests.post(base_url + "/login", json=payload)

    return response.json()["token"]


