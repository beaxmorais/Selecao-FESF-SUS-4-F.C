from datetime import date

import pytest
from fastapi.testclient import TestClient

pytestmark = pytest.mark.integration


def test_dashboard_returns_counts(client: TestClient, admin_headers, requester_headers):
    initial_response = client.get("/api/v1/reports/dashboard", headers=admin_headers)
    assert initial_response.status_code == 200
    initial_data = initial_response.json()
    assert initial_data["total_patients"] == 0
    assert initial_data["total_referrals"] == 0
    assert initial_data["pending_review"] == 0

    patient_response = client.post(
        "/api/v1/patients/",
        json={
            "full_name": "Paciente Dashboard",
            "sus_card": "700888999000111",
            "birth_date": "1987-06-06",
            "sex": "male",
            "city": "Guarulhos",
            "health_unit": "UBS Test",
        },
        headers=requester_headers,
    )
    patient_id = patient_response.json()["id"]

    client.post(
        "/api/v1/referrals/",
        json={
            "patient_id": patient_id,
            "reason": "Encaminhamento para dashboard",
            "clinical_criteria": [
                {"criterion_key": "infeccoes_recorrentes", "is_present": True}
            ],
        },
        headers=requester_headers,
    )

    dashboard_response = client.get("/api/v1/reports/dashboard", headers=admin_headers)
    assert dashboard_response.status_code == 200
    data = dashboard_response.json()
    assert data["total_patients"] == 1
    assert data["total_referrals"] == 1
    assert data["by_status"]["draft"] == 1
