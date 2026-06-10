"""Populate the database with realistic sample data.

Useful for demos, screenshots and a quick first run.

    python seed.py
"""

from __future__ import annotations

import sys

from dotenv import load_dotenv

# Ensure Unicode output works on Windows' default cp1252 console.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

from app.config import get_config
from app.db import Database
from app.services import HospitalService

PATIENTS = [
    ("Aarav Sharma", 34, "Fractured wrist", "9876543210"),
    ("Priya Nair", 28, "Migraine", "9123456780"),
    ("Rahul Verma", 52, "Hypertension", "9988776655"),
    ("Sneha Iyer", 41, "Diabetes follow-up", "9001122334"),
]

DOCTORS = [
    ("Dr. Meera Joshi", 45, "Cardiology", "9810000001"),
    ("Dr. Arjun Rao", 38, "Orthopedics", "9810000002"),
    ("Dr. Kavya Menon", 50, "Neurology", "9810000003"),
]

WORKERS = [
    ("Ramesh Kumar", 36, "Ward Attendant", "9820000001"),
    ("Lakshmi Devi", 42, "Housekeeping", "9820000002"),
]


def main() -> None:
    db = Database(get_config().DATABASE_URL)
    db.init_schema()
    service = HospitalService(db)

    for row in PATIENTS:
        service.add_patient(*row)
    for row in DOCTORS:
        service.add_doctor(*row)
    for row in WORKERS:
        service.add_worker(*row)

    counts = service.counts()
    print("✓ Seed complete:", counts)


if __name__ == "__main__":
    main()
