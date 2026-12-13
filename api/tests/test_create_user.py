import pytest

from api.utilities.json_reader import JSONReader
from api.services.user_service import UserService


user_data = JSONReader.read_data("user_data.json")


@pytest.mark.smoke
@pytest.mark.parametrize("payload", user_data["users"])
def test_create_user(api_client, payload):

    user_service = UserService(api_client)

    response = user_service.create_user(payload)

    # Validate status code
    assert response.status_code == 201

    # Extract response data
    response_data = response.json()

    # Validate response fields
    assert response_data["name"] == payload["name"]
    assert response_data["username"] == payload["username"]
    assert response_data["email"] == payload["email"]

    # Validate generated ID
    assert "id" in response_data