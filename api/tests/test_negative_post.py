import pytest

from api.services.user_service import UserService


@pytest.mark.regression
def test_create_user_with_empty_payload(api_client):

    user_service = UserService(api_client)

    payload = {}

    response = user_service.create_user(payload)

    # Validate status code
    assert response.status_code == 201