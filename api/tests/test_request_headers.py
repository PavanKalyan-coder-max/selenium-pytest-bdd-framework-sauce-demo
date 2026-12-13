import pytest

from api.services.user_service import UserService


@pytest.mark.regression
def test_default_request_headers(api_client):

    user_service = UserService(api_client)

    response = user_service.get_user_by_id(1)

    # Validate status code
    assert response.status_code == 200

    # Validate request headers sent to server
    request_headers = response.request.headers

    assert request_headers["Accept"] == "application/json"

@pytest.mark.regression
def test_custom_request_headers(api_client):

    custom_headers = {
        "X-Test-Environment": "QA"
    }

    response = api_client.get(
        "/users/1",
        headers=custom_headers
    )

    assert response.status_code == 200

    request_headers = response.request.headers

    assert request_headers["Accept"] == "application/json"
    assert request_headers["X-Test-Environment"] == "QA"