"""Domain models and validation.

These dataclasses describe the three core entities and centralise the input
validation that the original scripts lacked entirely. Validation lives here so
both the web layer and the CLI enforce the exact same rules.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

# A pragmatic phone rule: 7-15 digits, optional leading +. Stored as text so
# leading zeros are preserved (the original int() cast silently dropped them).
_PHONE_RE = re.compile(r"^\+?\d{7,15}$")


class ValidationError(ValueError):
    """Raised when user-supplied data fails validation."""

    def __init__(self, errors: dict[str, str]):
        self.errors = errors
        super().__init__("; ".join(f"{k}: {v}" for k, v in errors.items()))


def _validate_person(name: str, age, phone: str, errors: dict[str, str]) -> int | None:
    name = (name or "").strip()
    if not name:
        errors["name"] = "Name is required."
    elif len(name) > 100:
        errors["name"] = "Name must be 100 characters or fewer."

    age_value: int | None = None
    try:
        age_value = int(age)
        if not 0 < age_value < 150:
            errors["age"] = "Age must be between 1 and 149."
    except (TypeError, ValueError):
        errors["age"] = "Age must be a whole number."

    phone = (phone or "").strip()
    if not _PHONE_RE.match(phone):
        errors["phone"] = "Phone must be 7-15 digits (optional leading +)."

    return age_value


@dataclass
class Patient:
    name: str
    age: int
    problem: str
    phone: str
    id: int | None = None
    created_at: str | None = None

    @classmethod
    def create(cls, name: str, age, problem: str, phone: str) -> Patient:
        errors: dict[str, str] = {}
        age_value = _validate_person(name, age, phone, errors)
        problem = (problem or "").strip()
        if not problem:
            errors["problem"] = "Problem/diagnosis is required."
        elif len(problem) > 200:
            errors["problem"] = "Problem must be 200 characters or fewer."
        if errors:
            raise ValidationError(errors)
        return cls(name=name.strip(), age=age_value, problem=problem, phone=phone.strip())


@dataclass
class Doctor:
    name: str
    age: int
    department: str
    phone: str
    id: int | None = None
    created_at: str | None = None

    @classmethod
    def create(cls, name: str, age, department: str, phone: str) -> Doctor:
        errors: dict[str, str] = {}
        age_value = _validate_person(name, age, phone, errors)
        department = (department or "").strip()
        if not department:
            errors["department"] = "Department is required."
        elif len(department) > 100:
            errors["department"] = "Department must be 100 characters or fewer."
        if errors:
            raise ValidationError(errors)
        return cls(name=name.strip(), age=age_value, department=department, phone=phone.strip())


@dataclass
class Worker:
    name: str
    age: int
    work_type: str
    phone: str
    id: int | None = None
    created_at: str | None = None

    @classmethod
    def create(cls, name: str, age, work_type: str, phone: str) -> Worker:
        errors: dict[str, str] = {}
        age_value = _validate_person(name, age, phone, errors)
        work_type = (work_type or "").strip()
        if not work_type:
            errors["work_type"] = "Type of work is required."
        elif len(work_type) > 100:
            errors["work_type"] = "Type of work must be 100 characters or fewer."
        if errors:
            raise ValidationError(errors)
        return cls(name=name.strip(), age=age_value, work_type=work_type, phone=phone.strip())
