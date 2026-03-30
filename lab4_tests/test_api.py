import requests

BASE_URL = "http://127.0.0.1:8000"

def test_register():
    res = requests.post(f"{BASE_URL}/register", json={
        "username": "testuser",
        "password": "123"
    })
    assert res.status_code in [200, 201]

def test_login():
    res = requests.post(f"{BASE_URL}/login", json={
        "username": "testuser",
        "password": "123"
    })
    assert res.status_code == 200
    assert "access_token" in res.json()