import pytest

def test_get_posts(api_client):
    response = api_client.get("posts")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    print("GET /posts ->", data[:1])  # print first post

def test_get_single_post(api_client):
    response = api_client.get("posts/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    print("GET /posts/1 ->", data)

def test_create_post(api_client):
    payload = {
        "title": "foo",
        "body": "bar",
        "userId": 1
    }
    response = api_client.post("posts", payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "foo"
    print("POST /posts ->", data)

def test_update_post(api_client):
    payload = {
        "id": 1,
        "title": "updated title",
        "body": "updated body",
        "userId": 1
    }
    response = api_client.put("posts/1", payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "updated title"
    print("PUT /posts/1 ->", data)

def test_delete_post(api_client):
    response = api_client.delete("posts/1")
    assert response.status_code == 200 or response.status_code == 204
    print("DELETE /posts/1 ->", response.status_code)
