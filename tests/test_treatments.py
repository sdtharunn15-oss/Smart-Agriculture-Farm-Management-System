import uuid

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def get_token():
    unique_id = uuid.uuid4().hex[:8]

    username = f"treatment_user_{unique_id}"
    email = f"treatment_{unique_id}@example.com"
    password = "TreatmentTest@123"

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


def test_get_treatments():
    token = get_token()

    response = client.get(
        "/api/v1/crop-treatments/",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_crop_treatments():
    token = get_token()

    response = client.get(
        "/api/v1/crops/999999/treatments",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code in [200, 404]


def test_create_treatment_without_token():
    response = client.post(
        "/api/v1/crop-treatments/",
        json={
            "crop_id": 1,
            "product_name": "NPK Fertilizer",
            "product_type": "Fertilizer",
            "quantity": 10,
            "applied_date": "2026-08-13",
            "cost": 500,
            "remarks": "Test application",
        },
    )

    assert response.status_code == 401