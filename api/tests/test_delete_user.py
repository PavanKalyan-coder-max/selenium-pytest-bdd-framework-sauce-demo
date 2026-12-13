import pytest

from api.services.user_service import UserService


@pytest.mark.regression
def test_delete_user(api_client):

    user_service = UserService(api_client)

    response = user_service.delete_user(user_id=1)

    # Validate status code
    assert response.status_code == 200

    # Validate response body
    response_data = response.json()

    assert isinstance(response_data, dict)
    assert response_data == {}