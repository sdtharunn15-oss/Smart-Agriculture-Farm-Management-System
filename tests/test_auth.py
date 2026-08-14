from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_register_user():
    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "testuser_auth",
            "email": "testauth@example.com",
            "password": "Test@12345",
            "role": "farmer",
        },
    )

    assert response.status_code in [201, 400]


def test_login_user():
    response = client.post(
        "/api/v1/auth/login",
        json={
            "username": "testuser_auth",
            "password": "Test@12345",
        },
    )

    assert response.status_code in [200, 401]


def test_get_me_without_token():
    response = client.get(
        "/api/v1/auth/me"
    )

    assert response.status_code == 401