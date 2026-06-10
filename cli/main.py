"""Refactored command-line interface.

This preserves the original terminal workflow (login → register / list /
search patients, doctors and workers) but routes every operation through the
same secure, validated service layer used by the web app. No more SQL
injection, no hardcoded plaintext password, no duplicated insert blocks.

Run with:
    python -m cli.main
"""

from __future__ import annotations

import os
import sys

from dotenv import load_dotenv

# Ensure Unicode output works on Windows' default cp1252 console.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

# Allow running both as a module and as a script.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.config import get_config  # noqa: E402
from app.db import Database  # noqa: E402
from app.models import ValidationError  # noqa: E402
from app.services import AuthService, HospitalService  # noqa: E402

LINE = "-" * 47


def _input(prompt: str) -> str:
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
        sys.exit(0)


def _prompt_int(prompt: str) -> str:
    return _input(prompt)


def login(auth: AuthService) -> dict | None:
    print(LINE)
    print("HOSPITAL MANAGEMENT SYSTEM")
    print(LINE)
    for attempt in range(3):
        username = _input("Username: ")
        password = _input("Password: ")
        user = auth.verify(username, password)
        if user:
            print(f"\n✓ Welcome, {user['username']}!\n")
            return user
        print(f"✗ Invalid credentials ({2 - attempt} attempt(s) left).\n")
    return None


MENU = """
=============== MAIN MENU ===============
 1. Register Patient
 2. Register Doctor
 3. Register Worker
 4. List all Patients
 5. List all Doctors
 6. List all Workers
 7. Search Patient by name
 8. Search Doctor by name
 9. Search Worker by name
 10. Exit
=========================================
"""


def _register(service: HospitalService, entity: str) -> None:
    name = _input("Name: ")
    age = _prompt_int("Age: ")
    extra_label = {"patient": "Problem/Disease", "doctor": "Department", "worker": "Type of work"}[entity]
    extra = _input(f"{extra_label}: ")
    phone = _input("Phone number: ")
    try:
        if entity == "patient":
            service.add_patient(name, age, extra, phone)
        elif entity == "doctor":
            service.add_doctor(name, age, extra, phone)
        else:
            service.add_worker(name, age, extra, phone)
        print("✓ Successfully registered.\n")
    except ValidationError as exc:
        print("✗ Could not register:")
        for message in exc.errors.values():
            print(f"   - {message}")
        print()


def _show(records: list[dict]) -> None:
    if not records:
        print("  (no records found)\n")
        return
    for r in records:
        extra = r.get("problem") or r.get("department") or r.get("work_type")
        print(f"  #{r['id']:<3} {r['name']:<20} age {r['age']:<4} {extra:<22} {r['phone']}")
    print()


def main() -> None:
    config = get_config()
    db = Database(config.DATABASE_URL)
    db.init_schema()
    auth = AuthService(db)
    auth.ensure_admin(config.ADMIN_USERNAME, config.ADMIN_PASSWORD)
    service = HospitalService(db)

    if login(auth) is None:
        print("Too many failed attempts. Exiting.")
        sys.exit(1)

    actions = {
        "1": lambda: _register(service, "patient"),
        "2": lambda: _register(service, "doctor"),
        "3": lambda: _register(service, "worker"),
        "4": lambda: _show(service.list_all("patient")),
        "5": lambda: _show(service.list_all("doctor")),
        "6": lambda: _show(service.list_all("worker")),
        "7": lambda: _show(service.search("patient", _input("Enter name: "))),
        "8": lambda: _show(service.search("doctor", _input("Enter name: "))),
        "9": lambda: _show(service.search("worker", _input("Enter name: "))),
    }

    while True:
        print(MENU)
        choice = _input("Enter your choice: ").strip()
        if choice == "10":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("✗ Invalid choice. Please pick 1-10.\n")


if __name__ == "__main__":
    main()
