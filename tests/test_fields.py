from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def get_token():
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "field_test_user",
            "email": "fieldtest@example.com",
            "password": "Test@12345",
            "role": "farm_manager",
        },
    )

    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "username": "field_test_user",
            "password": "Test@12345",
        },
    )

    assert login_response.status_code == 200

    return login_response.json()["access_token"]


def create_farm(token):
    response = client.post(
        "/api/v1/farms/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "farm_name": "Field Test Farm",
            "location": "Chennai",
            "total_area": 100,
            "owner_name": "Field Test Owner",
            "status": "Active",
        },
    )

    if response.status_code == 201:
        return response.json()["id"]

    # If farm already exists, get it from the list
    response = client.get(
        "/api/v1/farms/",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200

    farms = response.json()

    for farm in farms:
        if farm["farm_name"] == "Field Test Farm":
            return farm["id"]

    raise AssertionError("Farm could not be created or found")


def test_create_field():
    token = get_token()

    farm_id = create_farm(token)

    response = client.post(
        f"/api/v1/farms/{farm_id}/fields",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "field_name": "Field A",
            "area": 20,
            "soil_type": "Loamy",
            "irrigation_type": "Drip",
            "status": "Active",
        },
    )

    assert response.status_code in [201, 400]


def test_get_farm_fields():
    token = get_token()

    farm_id = create_farm(token)

    response = client.get(
        f"/api/v1/farms/{farm_id}/fields",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200


def test_create_field_without_token():
    response = client.post(
        "/api/v1/farms/1/fields",
        json={
            "field_name": "Unauthorized Field",
            "area": 10,
            "soil_type": "Loamy",
            "irrigation_type": "Drip",
            "status": "Active",
        },
    )

    assert response.status_code == 401