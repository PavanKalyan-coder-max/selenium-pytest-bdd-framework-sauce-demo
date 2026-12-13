import pytest

from api.auth.token_manager import TokenManager


@pytest.mark.regression
def test_generate_bearer_token_header():

    token = "abc123xyz"

    headers = TokenManager.get_bearer_token(token)

    assert headers["Authorization"] == "Bearer abc123xyz"


@pytest.mark.regression
def test_generate_bearer_token_with_empty_value():

    with pytest.raises(ValueError):
        TokenManager.get_bearer_token("")
