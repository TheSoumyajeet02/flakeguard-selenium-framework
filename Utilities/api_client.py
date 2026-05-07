import requests
from Utilities.config_reader import get_config

class APIClient:

    def __init__(self, token=None):
        self.API_base_url = get_config("API_base_url")
        self.headers = {
            "Content-Type": "application/json"
        }

        if token:
            self.headers["Authorization"] = f"Bearer {token}"

    def get(self, endpoint , headers=None):
        return requests.get(self.API_base_url + endpoint, headers=self.headers)

    def post(self, endpoint, payload=None, headers=None):
        return requests.post(self.API_base_url + endpoint, json=payload, headers=self.headers)

    def put(self, endpoint, payload=None, headers=None):
        return requests.put(self.API_base_url + endpoint, json=payload, headers=self.headers)

    def delete(self, endpoint, headers=None):
        return requests.delete(self.API_base_url + endpoint, headers=self.headers)