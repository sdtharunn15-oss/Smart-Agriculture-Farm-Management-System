from datetime import date
import uuid

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def get_token():
    unique_id = uuid.uuid4().hex[:8]

    username = f"crop_user_{unique_id}"
    email = f"crop_{unique_id}@example.com"
    password = "CropTest@123"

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


def create_farm(token):
    unique_id = uuid.uuid4().hex[:8]

    response = client.post(
        "/api/v1/farms/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "farm_name": f"Crop Test Farm {unique_id}",
            "location": "Chennai",
            "total_area": 100,
            "owner_name": "Crop Test Owner",
            "status": "Active",
        },
    )

    assert response.status_code in [200, 201], response.text

    return response.json()["id"]


def create_field(token, farm_id):
    unique_id = uuid.uuid4().hex[:8]

    response = client.post(
        f"/api/v1/farms/{farm_id}/fields",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "field_name": f"Crop Test Field {unique_id}",
            "area": 20,
            "soil_type": "Loamy",
            "irrigation_type": "Drip",
            "status": "Active",
        },
    )

    assert response.status_code in [200, 201], response.text

    return response.json()["id"]


def test_create_crop():
    token = get_token()

    farm_id = create_farm(token)
    field_id = create_field(token, farm_id)

    response = client.post(
        "/api/v1/crops/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "field_id": field_id,
            "crop_name": "Rice",
            "crop_type": "Paddy",
            "planting_date": "2026-08-13",
            "expected_harvest_date": "2026-12-01",
            "seed_quantity": 25,
            "status": "Planned",
        },
    )

    assert response.status_code in [200, 201, 400], response.text


def test_get_crops():
    token = get_token()

    response = client.get(
        "/api/v1/crops/",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_crop_not_found():
    token = get_token()

    response = client.get(
        "/api/v1/crops/999999",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 404


def test_update_crop_not_found():
    token = get_token()

    response = client.put(
        "/api/v1/crops/999999",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "crop_name": "Updated Rice"
        },
    )

    assert response.status_code == 404


def test_create_crop_without_token():
    response = client.post(
        "/api/v1/crops/",
        json={
            "field_id": 1,
            "crop_name": "Rice",
            "crop_type": "Paddy",
            "planting_date": "2026-08-13",
            "expected_harvest_date": "2026-12-01",
            "seed_quantity": 25,
            "status": "Planned",
        },
    )

    assert response.status_code == 401