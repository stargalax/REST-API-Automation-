def test_get_users_page_2(api_client):
    response = api_client.get("users?page=2")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
