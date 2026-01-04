def test_create_user(api_client):
    payload = {
        "name": "John Doe",
        "avatar": "https://i.pravatar.cc/150?img=3"
    }
    response = api_client.post("users", payload)
    assert response.status_code == 201  # 201 = Created
    data = response.json()
    assert data["name"] == payload["name"]
    assert "id" in data
    assert "createdAt" in data
