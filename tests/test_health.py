from datetime import date

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def get_token():
    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "health_test_user",
            "email": "health_test@example.com",
            "password": "HealthTest@123",
            "role": "farm_manager",
        },
    )

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "username": "health_test_user",
            "password": "HealthTest@123",
        },
    )

    assert login_response.status_code == 200, login_response.text

    return login_response.json()["access_token"]


def test_get_crop_health():
    token = get_token()

    response = client.get(
        "/api/v1/crop-health/",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_crop_health_history_not_found():
    token = get_token()

    response = client.get(
        "/api/v1/crops/999999/health-history",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code in [200, 404]


def test_create_crop_health_without_token():
    response = client.post(
        "/api/v1/crop-health/",
        json={
            "crop_id": 1,
            "inspection_date": str(date.today()),
            "health_status": "Healthy",
            "disease_name": None,
            "severity": None,
            "remarks": "Healthy crop",
        },
    )

    assert response.status_code == 401