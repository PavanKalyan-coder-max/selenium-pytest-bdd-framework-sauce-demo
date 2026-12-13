import pytest

from api.services.user_service import UserService
from api.utilities.schema_validator import SchemaValidator

@pytest.mark.smoke
def test_get_users(api_client):

    user_service = UserService(api_client)

    response = user_service.get_users()

    # Response time validation
    response_time = response.elapsed.total_seconds()

    assert response_time < 30, (
        f"API response took too long: {response_time} seconds"
    )

    # Status code validation
    assert response.status_code == 200

    # Response body validation
    users = response.json()

    assert len(users) == 10
    assert isinstance(users, list)
    assert isinstance(users[0], dict)

    assert "id" in users[0]
    assert "name" in users[0]
    assert "username" in users[0]
    assert "email" in users[0]

    # Response data type validation
    assert isinstance(users[0]["id"], int)
    assert isinstance(users[0]["name"], str)
    assert isinstance(users[0]["username"], str)
    assert isinstance(users[0]["email"], str)

    # Mandatory field validation
    assert users[0]["name"] is not None
    assert users[0]["username"] is not None
    assert users[0]["email"] is not None

    # Empty string validation
    assert users[0]["name"].strip() != ""
    assert users[0]["username"].strip() != ""
    assert users[0]["email"].strip() != ""

@pytest.mark.regression
@pytest.mark.parametrize(
    "user_id, expected_status",
    [
        (1, 200),
        (2, 200),
        (3, 200),
        (9999, 404)
    ]
)
def test_get_user_by_id(api_client, user_id, expected_status):

    user_service = UserService(api_client)

    response = user_service.get_user_by_id(user_id)

    assert response.status_code == expected_status

    if expected_status == 200:

        user = response.json()

        assert user["id"] == user_id
        assert "name" in user
        assert "email" in user

@pytest.mark.regression
def test_get_user_response_schema(api_client):

    user_service = UserService(api_client)

    response = user_service.get_user_by_id(1)

    # Validate status code
    assert response.status_code == 200

    # Validate JSON schema
    SchemaValidator.validate_response(
        response_data=response.json(),
        schema_file="user_schema.json"
    )