import pytest

from api.services.user_service import UserService


@pytest.mark.regression
def test_get_user_and_then_get_user_posts(api_client):

    user_service = UserService(api_client)

    # First API call: Get user details
    user_response = user_service.get_user_by_id(1)

    assert user_response.status_code == 200

    user_data = user_response.json()

    # Extract user ID from the first response
    user_id = user_data["id"]

    # Second API call: Get posts using the extracted user ID
    posts_response = user_service.get_posts_by_user_id(user_id)

    assert posts_response.status_code == 200

    posts = posts_response.json()

    assert isinstance(posts, list)
    assert len(posts) > 0

    # Verify all posts belong to the extracted user ID
    assert all(post["userId"] == user_id for post in posts)