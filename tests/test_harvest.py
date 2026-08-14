import uuid

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def get_token():
    unique_id = uuid.uuid4().hex[:8]

    username = f"harvest_user_{unique_id}"
    email = f"harvest_{unique_id}@example.com"
    password = "HarvestTest@123"

    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "username": username,
            "email": email,
            "password": password,
            "role": "farm_manager",
        },
    )

    assert register_response.status_code in [200, 201], (
        f"Registration failed: {register_response.text}"
    )

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "username": username,
            "password": password,
        },
    )

    assert login_response.status_code == 200, (
        f"Login failed: {login_response.text}"
    )

    return login_response.json()["access_token"]


def test_get_harvests():
    token = get_token()

    response = client.get(
        "/api/v1/harvests/",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_harvest_not_found():
    token = get_token()

    response = client.get(
        "/api/v1/harvests/999999",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 404


def test_get_crop_harvest():
    token = get_token()

    response = client.get(
        "/api/v1/crops/999999/harvest",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code in [200, 404]


def test_create_harvest_without_token():
    response = client.post(
        "/api/v1/harvests/",
        json={
            "crop_id": 1,
            "harvest_date": "2026-12-01",
            "quantity": 100,
            "unit": "kg",
            "quality_grade": "A",
            "storage_location": "Main Storage",
        },
    )

    assert response.status_code == 401