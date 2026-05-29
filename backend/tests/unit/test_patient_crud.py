from datetime import date

import pytest

from app.crud.patient import create_patient, delete_patient, get_patient, get_patients, update_patient
from app.models import Sex
from app.schemas import PatientCreate, PatientUpdate

pytestmark = pytest.mark.unit


def test_create_and_get_patient(db):
    patient_in = PatientCreate(
        full_name="Maria Silva",
        sus_card="700111222333444",
        birth_date=date(1990, 3, 15),
        sex=Sex.female,
        city="São Paulo",
        health_unit="UBS Centro",
    )
    created = create_patient(db, patient_in)

    fetched = get_patient(db, created.id)
    assert fetched is not None
    assert fetched.full_name == "Maria Silva"
    assert fetched.sus_card == "700111222333444"


def test_list_patients_ordered_by_name(db):
    create_patient(
        db,
        PatientCreate(
            full_name="Carlos",
            sus_card="700111222333445",
            birth_date=date(1985, 1, 1),
            sex=Sex.male,
            city="Campinas",
            health_unit="UBS Norte",
        ),
    )
    create_patient(
        db,
        PatientCreate(
            full_name="Ana",
            sus_card="700111222333446",
            birth_date=date(1992, 2, 2),
            sex=Sex.female,
            city="Santos",
            health_unit="UBS Sul",
        ),
    )

    patients = get_patients(db)
    assert [patient.full_name for patient in patients] == ["Ana", "Carlos"]


def test_update_and_delete_patient(db):
    created = create_patient(
        db,
        PatientCreate(
            full_name="João",
            sus_card="700111222333447",
            birth_date=date(1978, 7, 7),
            sex=Sex.male,
            city="Ribeirão Preto",
            health_unit="UBS Leste",
        ),
    )

    updated = update_patient(db, created, PatientUpdate(city="Araraquara"))
    assert updated.city == "Araraquara"

    delete_patient(db, updated)
    assert get_patient(db, created.id) is None
