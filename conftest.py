import pytest
from utils.api_client import APIClient

@pytest.fixture(scope="session")
def api_client():
    # JSONPlaceholder base URL
    client = APIClient("https://jsonplaceholder.typicode.com")
    return client
