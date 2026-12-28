import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_user():
    response = requests.get(f"{BASE_URL}/users/1", timeout=10)

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == 1
    assert "@" in body["email"]


def test_create_post():
    payload = {"title": "QA test", "body": "hello", "userId": 1}

    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)

    assert response.status_code == 201
    assert response.json()["title"] == payload["title"]


def test_unknown_user_returns_404():
    response = requests.get(f"{BASE_URL}/users/9999", timeout=10)

    assert response.status_code == 404