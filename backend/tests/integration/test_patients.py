import pytest
from fastapi.testclient import TestClient

pytestmark = pytest.mark.integration


def test_requester_can_create_list_and_update_patient(client: TestClient, requester_headers):
    create_response = client.post(
        "/api/v1/patients/",
        json={
            "full_name": "Paciente Integração",
            "sus_card": "700555666777888",
            "birth_date": "1991-04-10",
            "sex": "female",
            "city": "Sorocaba",
            "health_unit": "UBS Test",
        },
        headers=requester_headers,
    )
    assert create_response.status_code == 201
    patient_id = create_response.json()["id"]

    list_response = client.get("/api/v1/patients/", headers=requester_headers)
    assert list_response.status_code == 200
    assert any(item["id"] == patient_id for item in list_response.json())

    update_response = client.patch(
        f"/api/v1/patients/{patient_id}",
        json={"city": "Itu"},
        headers=requester_headers,
    )
    assert update_response.status_code == 200
    assert update_response.json()["city"] == "Itu"


def test_admin_can_delete_patient(client: TestClient, requester_headers, admin_headers):
    create_response = client.post(
        "/api/v1/patients/",
        json={
            "full_name": "Paciente Removível",
            "sus_card": "700666777888999",
            "birth_date": "1988-08-08",
            "sex": "male",
            "city": "Jundiaí",
            "health_unit": "UBS Test",
        },
        headers=requester_headers,
    )
    patient_id = create_response.json()["id"]

    delete_response = client.delete(f"/api/v1/patients/{patient_id}", headers=admin_headers)
    assert delete_response.status_code == 204

    read_response = client.get(f"/api/v1/patients/{patient_id}", headers=admin_headers)
    assert read_response.status_code == 404


def test_requester_cannot_delete_patient(client: TestClient, requester_headers):
    create_response = client.post(
        "/api/v1/patients/",
        json={
            "full_name": "Paciente Protegido",
            "sus_card": "700777888999000",
            "birth_date": "1984-12-12",
            "sex": "female",
            "city": "Osasco",
            "health_unit": "UBS Test",
        },
        headers=requester_headers,
    )
    patient_id = create_response.json()["id"]

    delete_response = client.delete(f"/api/v1/patients/{patient_id}", headers=requester_headers)
    assert delete_response.status_code == 403
