"""Dashboard / home routes."""

from __future__ import annotations

from flask import Blueprint, current_app, render_template

from .auth import login_required

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
@login_required
def dashboard():
    counts = current_app.hospital.counts()  # type: ignore[attr-defined]
    return render_template("dashboard.html", counts=counts)


@main_bp.route("/healthz")
def healthz():
    """Lightweight liveness probe for deployment platforms."""
    return {"status": "ok"}, 200
