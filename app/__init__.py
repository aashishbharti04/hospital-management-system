"""Flask application factory.

Wires together configuration, the database, security middleware (CSRF +
security headers) and the route blueprints. Import ``create_app`` to build a
configured application instance.
"""

from __future__ import annotations

from flask import Flask, render_template
from flask_wtf.csrf import CSRFProtect

from .config import Config, get_config
from .db import Database
from .services import AuthService, HospitalService

csrf = CSRFProtect()


def create_app(config_name: str | None = None) -> Flask:
    app = Flask(__name__)
    config_class = get_config(config_name)
    app.config.from_object(config_class)

    # -- core services -------------------------------------------------------
    db = Database(app.config["DATABASE_URL"])
    db.init_schema()
    AuthService(db).ensure_admin(
        app.config["ADMIN_USERNAME"], app.config["ADMIN_PASSWORD"]
    )

    # Attach singletons to the app so blueprints can reach them.
    app.db = db  # type: ignore[attr-defined]
    app.hospital = HospitalService(db)  # type: ignore[attr-defined]
    app.auth = AuthService(db)  # type: ignore[attr-defined]

    # -- security ------------------------------------------------------------
    csrf.init_app(app)
    _register_security_headers(app)

    # -- blueprints ----------------------------------------------------------
    from .routes.api import api_bp
    from .routes.auth import auth_bp
    from .routes.entities import entities_bp
    from .routes.main import main_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(entities_bp)
    app.register_blueprint(api_bp)
    csrf.exempt(api_bp)  # API uses its own auth check; CSRF is for form posts.

    # -- template globals (footer, SEO, branding) ----------------------------
    @app.context_processor
    def inject_globals():
        return {
            "PROJECT_NAME": app.config["PROJECT_NAME"],
            "CONTACT_EMAIL": app.config["CONTACT_EMAIL"],
            "SOCIAL_LINKEDIN": app.config["SOCIAL_LINKEDIN"],
            "SOCIAL_GITHUB": app.config["SOCIAL_GITHUB"],
            "SOCIAL_YOUTUBE": app.config["SOCIAL_YOUTUBE"],
            "SOCIAL_INSTAGRAM": app.config["SOCIAL_INSTAGRAM"],
            "CURRENT_YEAR": 2026,
        }

    # -- error handlers ------------------------------------------------------
    @app.errorhandler(404)
    def not_found(_):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(_):
        return render_template("errors/500.html"), 500

    return app


def _register_security_headers(app: Flask) -> None:
    """Add a baseline set of hardening headers to every response."""

    @app.after_request
    def set_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.headers.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; img-src 'self' data:; "
            "style-src 'self' 'unsafe-inline'; script-src 'self'; "
            "font-src 'self'; base-uri 'self'; frame-ancestors 'self'",
        )
        return response


__all__ = ["create_app", "Config"]
