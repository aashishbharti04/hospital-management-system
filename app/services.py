"""Business/service layer.

This is the single source of truth for hospital operations and is shared by
*both* the Flask web app and the command-line interface. All SQL is
parameterized; all writes go through the validated domain models.
"""

from __future__ import annotations

from typing import Any

from werkzeug.security import check_password_hash, generate_password_hash

from .db import Database
from .models import Doctor, Patient, Worker

# Entity registry keeps the three near-identical flows DRY (the original code
# duplicated the same insert/select block six times).
_ENTITIES = {
    "patient": {"table": "patients", "model": Patient, "extra": "problem"},
    "doctor": {"table": "doctors", "model": Doctor, "extra": "department"},
    "worker": {"table": "workers", "model": Worker, "extra": "work_type"},
}


class HospitalService:
    """High-level operations for patients, doctors and workers."""

    def __init__(self, db: Database) -> None:
        self.db = db

    # -- generic CRUD --------------------------------------------------------
    def add_patient(self, name, age, problem, phone) -> int:
        p = Patient.create(name, age, problem, phone)
        return self.db.execute(
            "INSERT INTO patients (name, age, problem, phone) VALUES (?, ?, ?, ?)",
            [p.name, p.age, p.problem, p.phone],
        )

    def add_doctor(self, name, age, department, phone) -> int:
        d = Doctor.create(name, age, department, phone)
        return self.db.execute(
            "INSERT INTO doctors (name, age, department, phone) VALUES (?, ?, ?, ?)",
            [d.name, d.age, d.department, d.phone],
        )

    def add_worker(self, name, age, work_type, phone) -> int:
        w = Worker.create(name, age, work_type, phone)
        return self.db.execute(
            "INSERT INTO workers (name, age, work_type, phone) VALUES (?, ?, ?, ?)",
            [w.name, w.age, w.work_type, w.phone],
        )

    def list_all(self, entity: str) -> list[dict[str, Any]]:
        table = _ENTITIES[entity]["table"]
        return self.db.query(f"SELECT * FROM {table} ORDER BY name COLLATE NOCASE")

    def search(self, entity: str, name: str) -> list[dict[str, Any]]:
        """Case-insensitive partial search by name.

        Note: the original code searched every table by the ``p_name`` column,
        which crashed for doctors and workers. This fixes that bug.
        """
        table = _ENTITIES[entity]["table"]
        like = f"%{(name or '').strip()}%"
        return self.db.query(
            f"SELECT * FROM {table} WHERE name LIKE ? ORDER BY name COLLATE NOCASE",
            [like],
        )

    def delete(self, entity: str, record_id: int) -> None:
        table = _ENTITIES[entity]["table"]
        self.db.execute(f"DELETE FROM {table} WHERE id = ?", [record_id])

    def counts(self) -> dict[str, int]:
        """Dashboard summary counts."""
        return {
            "patients": self._count("patients"),
            "doctors": self._count("doctors"),
            "workers": self._count("workers"),
        }

    def _count(self, table: str) -> int:
        row = self.db.query_one(f"SELECT COUNT(*) AS c FROM {table}")
        return int(row["c"]) if row else 0


class AuthService:
    """User authentication with hashed passwords (no more plaintext logins)."""

    def __init__(self, db: Database) -> None:
        self.db = db

    def ensure_admin(self, username: str, password: str) -> None:
        """Seed the default admin once, if no users exist."""
        existing = self.db.query_one("SELECT id FROM users LIMIT 1")
        if existing is None:
            self.db.execute(
                "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
                [username, generate_password_hash(password), "admin"],
            )

    def verify(self, username: str, password: str) -> dict[str, Any] | None:
        user = self.db.query_one(
            "SELECT * FROM users WHERE username = ?", [(username or "").strip()]
        )
        if user and check_password_hash(user["password_hash"], password or ""):
            return {"id": user["id"], "username": user["username"], "role": user["role"]}
        return None
