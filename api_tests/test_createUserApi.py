import requests
from Utilities.api_client import APIClient
from Utilities.endpoints import EndPoints

def test_create_user():
    #url = "https://jsonplaceholder.typicode.com/users"
    apiClient = APIClient()

    payload = {
        "name" : "dummyTest",
        "email" : "test@gandu.com"
    }

    #response =  requests.post(url, json=payload)
    response = apiClient.post(EndPoints.Create_Users , payload)

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "dummyTest"
    assert data["email"] == "test@gandu.com"