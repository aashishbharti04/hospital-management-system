"""Service-layer behaviour, including the bug fixes over the original code."""

from __future__ import annotations

import pytest

from app.models import ValidationError


def test_add_and_list_patient(service):
    service.add_patient("Asha", "30", "Fever", "9876543210")
    rows = service.list_all("patient")
    assert len(rows) == 1
    assert rows[0]["name"] == "Asha"


def test_search_is_case_insensitive_and_partial(service):
    service.add_patient("Asha Rani", "30", "Fever", "9876543210")
    assert len(service.search("patient", "asha")) == 1
    assert len(service.search("patient", "RANI")) == 1
    assert len(service.search("patient", "zzz")) == 0


def test_doctor_search_works():
    # Regression: the original searched doctors by a non-existent p_name column.
    from app.db import Database
    from app.services import HospitalService

    svc = HospitalService(Database("sqlite:///:memory:"))
    svc.db.init_schema()
    svc.add_doctor("Dr. Meera", "45", "Cardiology", "9810000001")
    assert len(svc.search("doctor", "meera")) == 1


def test_counts(service):
    service.add_patient("Asha", "30", "Fever", "9876543210")
    service.add_doctor("Dr. Rao", "40", "Ortho", "9810000002")
    counts = service.counts()
    assert counts == {"patients": 1, "doctors": 1, "workers": 0}


def test_invalid_input_rejected(service):
    with pytest.raises(ValidationError):
        service.add_patient("", "abc", "", "x")


def test_delete(service):
    new_id = service.add_worker("Ramesh", "36", "Cleaning", "9820000001")
    service.delete("worker", new_id)
    assert service.counts()["workers"] == 0
