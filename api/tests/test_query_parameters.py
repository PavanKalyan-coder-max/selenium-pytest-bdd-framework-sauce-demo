import pytest

from api.services.user_service import UserService


@pytest.mark.regression
def test_get_users_by_username(api_client):

    user_service = UserService(api_client)

    response = user_service.get_users_by_username(
        username="Bret"
    )

    # Validate status code
    assert response.status_code == 200

    # Extract response data
    users = response.json()

    # Validate response
    assert len(users) == 1
    assert users[0]["username"] == "Bret"