"""Shared pytest fixtures."""

from __future__ import annotations

import pytest

from app import create_app
from app.db import Database
from app.services import HospitalService


@pytest.fixture
def app():
    application = create_app("testing")
    yield application


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def service():
    db = Database("sqlite:///:memory:")
    db.init_schema()
    return HospitalService(db)


@pytest.fixture
def auth_client(client):
    """A test client already logged in as the default admin."""
    client.post("/login", data={"username": "admin", "password": "admin123"})
    return client
