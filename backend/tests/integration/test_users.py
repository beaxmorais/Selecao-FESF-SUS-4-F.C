import pytest
from fastapi.testclient import TestClient

pytestmark = pytest.mark.integration


def test_admin_can_list_and_create_users(client: TestClient, admin_headers):
    list_response = client.get("/api/v1/users/", headers=admin_headers)
    assert list_response.status_code == 200
    assert len(list_response.json()) >= 3

    create_response = client.post(
        "/api/v1/users/",
        json={
            "email": "novo.admin@test.com",
            "full_name": "Novo Admin",
            "role": "requester",
            "health_unit": "UBS Nova",
            "password": "senha123",
        },
        headers=admin_headers,
    )
    assert create_response.status_code == 201
    assert create_response.json()["email"] == "novo.admin@test.com"


def test_admin_cannot_delete_self(client: TestClient, admin_headers):
    me_response = client.get("/api/v1/auth/me", headers=admin_headers)
    admin_id = me_response.json()["id"]

    delete_response = client.delete(f"/api/v1/users/{admin_id}", headers=admin_headers)
    assert delete_response.status_code == 400


def test_duplicate_email_returns_bad_request(client: TestClient, admin_headers):
    payload = {
        "email": "duplicado@test.com",
        "full_name": "Usuário Duplicado",
        "role": "requester",
        "health_unit": "UBS Test",
        "password": "senha123",
    }
    first_response = client.post("/api/v1/users/", json=payload, headers=admin_headers)
    assert first_response.status_code == 201

    second_response = client.post("/api/v1/users/", json=payload, headers=admin_headers)
    assert second_response.status_code == 400
