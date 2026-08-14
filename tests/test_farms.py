from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def get_token():
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "farm_test_user",
            "email": "farmtest@example.com",
            "password": "Test@12345",
            "role": "farm_manager",
        },
    )

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "username": "farm_test_user",
            "password": "Test@12345",
        },
    )

    assert login_response.status_code == 200

    return login_response.json()["access_token"]


def test_create_farm():
    token = get_token()

    response = client.post(
        "/api/v1/farms/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "farm_name": "Test Green Farm",
            "location": "Chennai",
            "total_area": 100,
            "owner_name": "Test Owner",
            "status": "Active",
        },
    )

    assert response.status_code in [201, 400]


def test_get_farms():
    token = get_token()

    response = client.get(
        "/api/v1/farms/",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200


def test_get_farm_not_found():
    token = get_token()

    response = client.get(
        "/api/v1/farms/999999",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 404


def test_create_farm_without_token():
    response = client.post(
        "/api/v1/farms/",
        json={
            "farm_name": "Unauthorized Farm",
            "location": "Chennai",
            "total_area": 50,
            "owner_name": "Test Owner",
            "status": "Active",
        },
    )

    assert response.status_code == 401