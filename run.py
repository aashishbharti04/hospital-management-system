"""Web application entry point.

Usage:
    python run.py            # development server on http://127.0.0.1:5000
    gunicorn "run:app"       # production (see docs/DEPLOYMENT.md)
"""

from __future__ import annotations

import os

from dotenv import load_dotenv

load_dotenv()

from app import create_app  # noqa: E402  (import after env is loaded)

app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("FLASK_ENV", "development") == "development"
    app.run(host=os.getenv("HOST", "127.0.0.1"), port=port, debug=debug)
