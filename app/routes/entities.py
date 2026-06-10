"""Patient / Doctor / Worker routes.

The three entities share an almost identical UI and flow, so a single set of
parameterized routes serves all of them. This removes the six-way duplication
in the original script.
"""

from __future__ import annotations

from flask import (
    Blueprint,
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from ..models import ValidationError
from .auth import login_required

entities_bp = Blueprint("entities", __name__)

# UI/field metadata for each entity. ``extra`` is the type-specific field.
ENTITY_META = {
    "patients": {
        "singular": "Patient",
        "entity": "patient",
        "icon": "patient",
        "extra_field": "problem",
        "extra_label": "Problem / Diagnosis",
        "add": "add_patient",
    },
    "doctors": {
        "singular": "Doctor",
        "entity": "doctor",
        "icon": "doctor",
        "extra_field": "department",
        "extra_label": "Department",
        "add": "add_doctor",
    },
    "workers": {
        "singular": "Worker",
        "entity": "worker",
        "icon": "worker",
        "extra_field": "work_type",
        "extra_label": "Type of Work",
        "add": "add_worker",
    },
}


def _meta_or_404(kind: str) -> dict:
    meta = ENTITY_META.get(kind)
    if meta is None:
        abort(404)
    return meta


@entities_bp.route("/<kind>")
@login_required
def list_records(kind: str):
    meta = _meta_or_404(kind)
    service = current_app.hospital  # type: ignore[attr-defined]
    search = request.args.get("q", "").strip()
    records = service.search(meta["entity"], search) if search else service.list_all(meta["entity"])
    return render_template(
        "entity.html", kind=kind, meta=meta, records=records, search=search
    )


@entities_bp.route("/<kind>/add", methods=["POST"])
@login_required
def add_record(kind: str):
    meta = _meta_or_404(kind)
    service = current_app.hospital  # type: ignore[attr-defined]
    form = request.form
    try:
        getattr(service, meta["add"])(
            form.get("name"),
            form.get("age"),
            form.get(meta["extra_field"]),
            form.get("phone"),
        )
        flash(f"{meta['singular']} registered successfully.", "success")
    except ValidationError as exc:
        for message in exc.errors.values():
            flash(message, "error")
    return redirect(url_for("entities.list_records", kind=kind))


@entities_bp.route("/<kind>/<int:record_id>/delete", methods=["POST"])
@login_required
def delete_record(kind: str, record_id: int):
    meta = _meta_or_404(kind)
    current_app.hospital.delete(meta["entity"], record_id)  # type: ignore[attr-defined]
    flash(f"{meta['singular']} record deleted.", "success")
    return redirect(url_for("entities.list_records", kind=kind))
