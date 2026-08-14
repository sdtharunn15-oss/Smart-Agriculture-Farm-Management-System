import uuid

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def get_token():
    unique_id = uuid.uuid4().hex[:8]

    username = f"sales_user_{unique_id}"
    email = f"sales_{unique_id}@example.com"
    password = "SalesTest@123"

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


def test_get_sales():
    token = get_token()

    response = client.get(
        "/api/v1/sales/",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_sale_not_found():
    token = get_token()

    response = client.get(
        "/api/v1/sales/999999",
        headers={
            "Authorization": f"Bearer {token}"
        },
    )

    assert response.status_code == 404


def test_create_sale_without_token():
    response = client.post(
        "/api/v1/sales/",
        json={
            "harvest_id": 1,
            "buyer_name": "Test Buyer",
            "quantity": 10,
            "price_per_unit": 100,
            "sale_date": "2026-12-01",
            "payment_status": "Paid",
        },
    )

    assert response.status_code == 401