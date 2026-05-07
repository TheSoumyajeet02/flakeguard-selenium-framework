from Utilities.endpoints import EndPoints
from jsonschema import validate
from schemas.user_schema import user_schema

def test_getUser(auth_client):
    response = auth_client.get(EndPoints.Get_Users)

    response_time = response.elapsed.total_seconds()

    print("Response Time",response_time)


    assert response.status_code == 200
    assert response_time<3
    data = response.json()

    for user in data:
        validate(instance=user, schema=user_schema)