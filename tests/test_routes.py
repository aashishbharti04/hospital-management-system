"""Web route / auth / security behaviour."""

from __future__ import annotations


def test_dashboard_requires_login(client):
    resp = client.get("/", follow_redirects=False)
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]


def test_login_with_valid_credentials(client):
    resp = client.post("/login", data={"username": "admin", "password": "admin123"}, follow_redirects=True)
    assert resp.status_code == 200
    assert b"Dashboard" in resp.data


def test_login_with_invalid_credentials(client):
    resp = client.post("/login", data={"username": "admin", "password": "wrong"}, follow_redirects=True)
    assert b"Invalid username or password" in resp.data


def test_register_patient_via_web(auth_client):
    resp = auth_client.post(
        "/patients/add",
        data={"name": "Asha", "age": "30", "problem": "Fever", "phone": "9876543210"},
        follow_redirects=True,
    )
    assert resp.status_code == 200
    assert b"Asha" in resp.data


def test_security_headers_present(client):
    resp = client.get("/login")
    assert resp.headers.get("X-Content-Type-Options") == "nosniff"
    assert resp.headers.get("X-Frame-Options") == "SAMEORIGIN"
    assert "Content-Security-Policy" in resp.headers


def test_api_requires_auth(client):
    resp = client.get("/api/stats")
    assert resp.status_code == 401


def test_api_stats_when_authed(auth_client):
    resp = auth_client.get("/api/stats")
    assert resp.status_code == 200
    assert set(resp.get_json().keys()) == {"patients", "doctors", "workers"}


def test_unknown_kind_returns_404(auth_client):
    assert auth_client.get("/aliens").status_code == 404


def test_healthz(client):
    assert client.get("/healthz").get_json() == {"status": "ok"}
