import requests
from Utilities.api_client import APIClient
from Utilities.endpoints import EndPoints

def test_getUser():
    client = APIClient()

    response = client.get(EndPoints.Get_Users)

    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, list)