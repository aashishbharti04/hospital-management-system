# REST API Reference

A small JSON API mirrors the web functionality. All endpoints are prefixed with
`/api` and require an authenticated session (log in via the web `/login` first;
the session cookie authorises API calls).

Base URL (development): `http://127.0.0.1:5000`

## Authentication

The API uses the same session cookie as the web app. Unauthenticated requests
receive:

```json
HTTP 401
{ "error": "Authentication required." }
```

`<kind>` is one of: `patients`, `doctors`, `workers`.

---

### `GET /api/stats`
Returns record counts for the dashboard.

**Response `200`**
```json
{ "patients": 8, "doctors": 6, "workers": 4 }
```

---

### `GET /api/<kind>`
List or search records. Optional `q` performs a case-insensitive partial search by name.

**Example**
```bash
curl http://127.0.0.1:5000/api/patients?q=asha --cookie "session=<cookie>"
```

**Response `200`**
```json
{
  "count": 1,
  "results": [
    { "id": 1, "name": "Aarav Sharma", "age": 34, "problem": "Fractured wrist", "phone": "9876543210", "created_at": "2026-06-10 09:00:00" }
  ]
}
```

---

### `POST /api/<kind>`
Create a record. Send a JSON body. Field names per kind:

| Kind | Required fields |
|------|-----------------|
| `patients` | `name`, `age`, `problem`, `phone` |
| `doctors`  | `name`, `age`, `department`, `phone` |
| `workers`  | `name`, `age`, `work_type`, `phone` |

**Example**
```bash
curl -X POST http://127.0.0.1:5000/api/doctors \
  -H "Content-Type: application/json" \
  --cookie "session=<cookie>" \
  -d '{"name":"Dr. Meera Joshi","age":45,"department":"Cardiology","phone":"9810000001"}'
```

**Response `201`**
```json
{ "id": 7, "status": "created" }
```

**Validation error `422`**
```json
{
  "error": "Validation failed",
  "fields": { "phone": "Phone must be 7-15 digits (optional leading +)." }
}
```

---

## Status codes

| Code | Meaning |
|------|---------|
| `200` | OK |
| `201` | Created |
| `401` | Not authenticated |
| `404` | Unknown resource |
| `422` | Validation failed |

## Validation rules

- **name** — required, ≤ 100 chars
- **age** — integer, 1–149
- **phone** — 7–15 digits, optional leading `+` (stored as text)
- **problem / department / work_type** — required, ≤ 200 / 100 / 100 chars

> Note: the API blueprint is CSRF-exempt because it is intended for
> programmatic clients and relies on session auth. The browser forms remain
> CSRF-protected.
