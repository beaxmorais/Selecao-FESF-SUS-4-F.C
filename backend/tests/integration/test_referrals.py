from datetime import date

import pytest
from fastapi.testclient import TestClient

from tests.conftest import get_token

pytestmark = pytest.mark.integration


def _create_patient(client: TestClient, headers: dict[str, str], sus_card: str) -> int:
    response = client.post(
        "/api/v1/patients/",
        json={
            "full_name": f"Paciente {sus_card[-4:]}",
            "sus_card": sus_card,
            "birth_date": "1980-01-01",
            "sex": "female",
            "city": "São Paulo",
            "health_unit": "UBS Test",
        },
        headers=headers,
    )
    assert response.status_code == 201
    return response.json()["id"]


def test_requester_can_create_patient_and_referral(client: TestClient, requester_headers):
    patient_id = _create_patient(client, requester_headers, "700111222333444")

    referral_response = client.post(
        "/api/v1/referrals/",
        json={
            "patient_id": patient_id,
            "reason": "Suspeita hematológica",
            "lab_results": [
                {
                    "exam_name": "hemoglobina",
                    "value": 7.5,
                    "unit": "g/dL",
                    "collected_at": str(date.today()),
                }
            ],
            "clinical_criteria": [
                {"criterion_key": "dor_ossea_persistente", "is_present": True}
            ],
        },
        headers=requester_headers,
    )
    assert referral_response.status_code == 201
    data = referral_response.json()
    assert data["priority_score"] >= 5
    assert data["status"] == "draft"


def test_regulator_can_evaluate_referral(client: TestClient, requester_headers, regulator_headers):
    patient_id = _create_patient(client, requester_headers, "700999888777666")

    referral_response = client.post(
        "/api/v1/referrals/",
        json={
            "patient_id": patient_id,
            "reason": "Encaminhamento para avaliação",
            "clinical_criteria": [
                {"criterion_key": "infeccoes_recorrentes", "is_present": True}
            ],
        },
        headers=requester_headers,
    )
    referral_id = referral_response.json()["id"]

    submit_response = client.post(
        f"/api/v1/referrals/{referral_id}/submit",
        headers=requester_headers,
    )
    assert submit_response.status_code == 200

    evaluate_response = client.post(
        f"/api/v1/referrals/{referral_id}/evaluate",
        json={
            "decision": "approve",
            "priority": "low",
            "justification": "Critérios clínicos leves, acompanhamento ambulatorial.",
        },
        headers=regulator_headers,
    )
    assert evaluate_response.status_code == 200
    assert evaluate_response.json()["decision"] == "approve"


def test_regulator_can_return_referral(client: TestClient, requester_headers, regulator_headers):
    patient_id = _create_patient(client, requester_headers, "700444555666777")

    referral_response = client.post(
        "/api/v1/referrals/",
        json={
            "patient_id": patient_id,
            "reason": "Encaminhamento incompleto",
            "clinical_criteria": [
                {"criterion_key": "infeccoes_recorrentes", "is_present": True}
            ],
        },
        headers=requester_headers,
    )
    referral_id = referral_response.json()["id"]
    client.post(f"/api/v1/referrals/{referral_id}/submit", headers=requester_headers)

    evaluate_response = client.post(
        f"/api/v1/referrals/{referral_id}/evaluate",
        json={
            "decision": "return",
            "priority": "low",
            "justification": "Documentação insuficiente para regulação.",
        },
        headers=regulator_headers,
    )
    assert evaluate_response.status_code == 200
    assert evaluate_response.json()["decision"] == "return"


def test_requester_cannot_access_users(client: TestClient, requester_headers):
    response = client.get("/api/v1/users/", headers=requester_headers)
    assert response.status_code == 403


def test_preview_priority_endpoint(client: TestClient, requester_headers):
    response = client.post(
        "/api/v1/referrals/preview-priority",
        json={
            "lab_results": [
                {
                    "exam_name": "hemoglobina",
                    "value": 7.0,
                    "unit": "g/dL",
                    "collected_at": str(date.today()),
                }
            ],
            "clinical_criteria": [
                {"criterion_key": "dor_ossea_persistente", "is_present": True}
            ],
        },
        headers=requester_headers,
    )
    assert response.status_code == 200
    assert response.json()["calculated_priority"] in {"medium", "high", "urgent"}
