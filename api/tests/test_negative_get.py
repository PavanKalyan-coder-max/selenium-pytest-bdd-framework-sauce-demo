import pytest

from api.services.user_service import UserService


@pytest.mark.regression
def test_get_non_existing_user(api_client):

    user_service = UserService(api_client)

    response = user_service.get_user_by_id(9999)

    # Validate status code
    assert response.status_code == 404

    # Validate response body
    assert response.json() == {}