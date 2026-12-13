
import pytest

from api.clients.api_client import APIClient


@pytest.fixture(scope="session")
def api_client():

    client = APIClient(environment="QA")

    yield client

    client.close()
