"""JSON REST API.

A small read-mostly API that mirrors the web functionality and powers the
live search / skeleton-loading experience on the frontend. See
``docs/API.md`` for the full reference.
"""

from __future__ import annotations

from flask import Blueprint, current_app, jsonify, request, session

from ..models import ValidationError

api_bp = Blueprint("api", __name__, url_prefix="/api")

_VALID = {"patients", "doctors", "workers"}
_ENTITY = {"patients": "patient", "doctors": "doctor", "workers": "worker"}


def _require_auth():
    if not session.get("user"):
        return jsonify({"error": "Authentication required."}), 401
    return None


@api_bp.get("/stats")
def stats():
    if (resp := _require_auth()) is not None:
        return resp
    return jsonify(current_app.hospital.counts())  # type: ignore[attr-defined]


@api_bp.get("/<kind>")
def list_or_search(kind: str):
    if (resp := _require_auth()) is not None:
        return resp
    if kind not in _VALID:
        return jsonify({"error": "Unknown resource."}), 404
    service = current_app.hospital  # type: ignore[attr-defined]
    query = request.args.get("q", "").strip()
    records = service.search(_ENTITY[kind], query) if query else service.list_all(_ENTITY[kind])
    return jsonify({"count": len(records), "results": records})


@api_bp.post("/<kind>")
def create(kind: str):
    if (resp := _require_auth()) is not None:
        return resp
    if kind not in _VALID:
        return jsonify({"error": "Unknown resource."}), 404
    service = current_app.hospital  # type: ignore[attr-defined]
    data = request.get_json(silent=True) or {}
    try:
        if kind == "patients":
            new_id = service.add_patient(data.get("name"), data.get("age"), data.get("problem"), data.get("phone"))
        elif kind == "doctors":
            new_id = service.add_doctor(data.get("name"), data.get("age"), data.get("department"), data.get("phone"))
        else:
            new_id = service.add_worker(data.get("name"), data.get("age"), data.get("work_type"), data.get("phone"))
    except ValidationError as exc:
        return jsonify({"error": "Validation failed", "fields": exc.errors}), 422
    return jsonify({"id": new_id, "status": "created"}), 201
