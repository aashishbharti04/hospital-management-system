"""Validation rules for the domain models."""

from __future__ import annotations

import pytest

from app.models import Doctor, Patient, ValidationError, Worker


def test_patient_valid():
    p = Patient.create("  Asha  ", "30", " Fever ", "9876543210")
    assert p.name == "Asha"
    assert p.age == 30
    assert p.problem == "Fever"


def test_patient_requires_name():
    with pytest.raises(ValidationError) as exc:
        Patient.create("", "30", "Fever", "9876543210")
    assert "name" in exc.value.errors


@pytest.mark.parametrize("bad_age", ["abc", "-5", "0", "200", ""])
def test_age_validation(bad_age):
    with pytest.raises(ValidationError) as exc:
        Patient.create("Asha", bad_age, "Fever", "9876543210")
    assert "age" in exc.value.errors


@pytest.mark.parametrize("bad_phone", ["123", "phone", "12345678901234567", ""])
def test_phone_validation(bad_phone):
    with pytest.raises(ValidationError) as exc:
        Patient.create("Asha", "30", "Fever", bad_phone)
    assert "phone" in exc.value.errors


def test_phone_preserves_leading_zero():
    # The original int() cast silently dropped leading zeros — this guards it.
    p = Patient.create("Asha", "30", "Fever", "0123456789")
    assert p.phone == "0123456789"


def test_doctor_requires_department():
    with pytest.raises(ValidationError) as exc:
        Doctor.create("Dr. Rao", "40", "", "9876543210")
    assert "department" in exc.value.errors


def test_worker_requires_work_type():
    with pytest.raises(ValidationError) as exc:
        Worker.create("Ramesh", "40", "", "9876543210")
    assert "work_type" in exc.value.errors
