import pytest

from api.services.user_service import UserService


@pytest.mark.regression
def test_update_user(api_client):

    user_service = UserService(api_client)

    payload = {
        "name": "Pavan Kumar",
        "username": "pavan123",
        "email": "pavan.updated@example.com"
    }

    response = user_service.update_user(
        user_id=1,
        payload=payload
    )

    # Validate status code
    assert response.status_code == 200

    # Validate response body
    response_data = response.json()

    assert response_data["id"] == 1
    assert response_data["name"] == payload["name"]
    assert response_data["username"] == payload["username"]
    assert response_data["email"] == payload["email"]