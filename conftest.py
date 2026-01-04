import pytest
from utils.api_client import APIClient

BASE_URL = "https://695a977d950475ada467295d.mockapi.io"

@pytest.fixture(scope="session")
def api_client():
    """Session-wide API client, reused across all tests."""
    client = APIClient(BASE_URL)
    return client
