import pytest

from api.services.user_service import UserService


@pytest.mark.regression
def test_get_posts_by_multiple_filters(api_client):

    user_service = UserService(api_client)

    response = user_service.get_posts_by_filters(
        user_id=1,
        post_id=1
    )

    # Validate status code
    assert response.status_code == 200

    # Extract response data
    posts = response.json()

    # Validate response
    assert len(posts) == 1
    assert posts[0]["userId"] == 1
    assert posts[0]["id"] == 1