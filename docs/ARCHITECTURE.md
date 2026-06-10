# Architecture

This document explains how the Hospital Management System is structured and why.

## Goals

1. **Preserve every original feature** (login, register/list/search patients, doctors, workers).
2. **One source of truth** for business logic, shared by the web app, the CLI and the API.
3. **Secure by default** — parameterized SQL, hashed passwords, validated input, env-based secrets.
4. **Easy to run** — zero-config SQLite, optional MySQL.

## Layered design

```
┌──────────────────────────────────────────────────────────────┐
│  Interfaces                                                    │
│  ┌───────────────┐   ┌───────────────┐   ┌─────────────────┐  │
│  │  Web (Flask)  │   │   CLI         │   │  REST API       │  │
│  │  routes/*.py  │   │  cli/main.py  │   │  routes/api.py  │  │
│  └──────┬────────┘   └──────┬────────┘   └────────┬────────┘  │
│         └───────────────────┴─────────────────────┘           │
│                              ▼                                 │
│  Service layer  ── app/services.py (HospitalService, AuthService)
│                              ▼                                 │
│  Domain + validation ── app/models.py (Patient/Doctor/Worker) │
│                              ▼                                 │
│  Data access ── app/db.py (parameterized; SQLite | MySQL)     │
│                              ▼                                 │
│  Database (SQLite file by default, MySQL optional)            │
└──────────────────────────────────────────────────────────────┘
```

### Why this matters
Because the **web app and CLI both call `HospitalService`**, a fix or feature
written once is available everywhere, and they can never drift apart. The
original project duplicated the same insert/select logic six times across two
files; this collapses it into a single, tested module.

## Key modules

| Module | Responsibility |
|--------|----------------|
| `app/config.py` | Environment-driven configuration; per-env classes (dev/prod/testing). |
| `app/db.py` | Dialect-aware connection helper. Writes `?` placeholders, translates to `%s` for MySQL. Closes the original SQL-injection holes. |
| `app/models.py` | Dataclasses + validation. Raises `ValidationError(errors: dict)`. |
| `app/services.py` | `HospitalService` (CRUD, search, counts) and `AuthService` (hashed login, admin seeding). |
| `app/__init__.py` | App factory: wires config, DB, CSRF, security headers, blueprints, error handlers, template globals. |
| `app/routes/` | Thin HTTP controllers — auth, dashboard, entities (DRY for all three types), and the JSON API. |
| `cli/main.py` | Terminal interface over the same service layer. |

## Request lifecycle (web)

1. `create_app()` builds the Flask app, initialises the schema and seeds the default admin.
2. A request hits a blueprint route. Protected routes use the `@login_required` guard.
3. The route validates/forwards input to `HospitalService`.
4. The service builds a **parameterized** query and runs it through `Database`.
5. The route renders a Jinja template (server-side) and returns it with security headers applied in an `after_request` hook.

## Data model

| Table | Columns |
|-------|---------|
| `users` | id, username (unique), password_hash, role, created_at |
| `patients` | id, name, age, problem, phone, created_at |
| `doctors` | id, name, age, department, phone, created_at |
| `workers` | id, name, age, work_type, phone, created_at |

`phone` is stored as text to preserve leading zeros (the original `int()` cast dropped them).

## Frontend approach

Server-rendered Jinja templates + a single dependency-free `main.css` (design
tokens, dark/light themes, responsive, animations) and a small progressive-
enhancement `app.js` (theme toggle, mobile nav, toasts, live stat counters).
No build step is required, which keeps the project approachable and the bundle
tiny. Everything degrades gracefully without JavaScript.

## Scalability notes

- The data layer is isolated behind `Database`, so swapping SQLite → MySQL is a
  one-line `DATABASE_URL` change.
- The service layer is stateless and safe to run behind multiple WSGI workers.
- The entity routes are metadata-driven (`ENTITY_META`), so adding a new record
  type is mostly configuration.
