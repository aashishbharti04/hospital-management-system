# Deployment Guide

The web app exposes a WSGI callable at `run:app`, so it deploys anywhere that
runs Python.

## Before you deploy — checklist
- [ ] Set a strong `SECRET_KEY` (`python -c "import secrets; print(secrets.token_hex(32))"`).
- [ ] Change `ADMIN_USERNAME` and `ADMIN_PASSWORD`.
- [ ] `FLASK_ENV=production` and `SESSION_COOKIE_SECURE=true`.
- [ ] Point `DATABASE_URL` at a managed database (for multi-instance setups).
- [ ] Serve behind HTTPS (reverse proxy or platform TLS).

---

## Option 1 — Gunicorn (Linux / macOS)

```bash
pip install -r requirements.txt gunicorn
export SECRET_KEY="..." FLASK_ENV=production SESSION_COOKIE_SECURE=true
gunicorn "run:app" --bind 0.0.0.0:8000 --workers 3
```

## Option 2 — Waitress (Windows)

```bash
pip install -r requirements.txt waitress
waitress-serve --port=8000 run:app
```

## Option 3 — Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn
COPY . .
ENV FLASK_ENV=production
EXPOSE 8000
CMD ["gunicorn", "run:app", "--bind", "0.0.0.0:8000", "--workers", "3"]
```

```bash
docker build -t hms .
docker run -p 8000:8000 -e SECRET_KEY="..." -e SESSION_COOKIE_SECURE=true hms
```

## Option 4 — Render

1. Push the repo to GitHub.
2. **New → Web Service**, connect the repo.
3. **Build command:** `pip install -r requirements.txt gunicorn`
4. **Start command:** `gunicorn run:app`
5. Add env vars: `SECRET_KEY`, `FLASK_ENV=production`, `SESSION_COOKIE_SECURE=true`, and `DATABASE_URL` (if using a managed DB).

## Option 5 — Railway

1. **New Project → Deploy from GitHub repo.**
2. Railway auto-detects Python. Set the start command to `gunicorn run:app`.
3. Add the same environment variables as above.

---

## Database notes

- **SQLite** is fine for a single instance / demo. The file lives next to the app
  (`hospital.db`). Use a persistent disk/volume so it survives restarts.
- **MySQL** is recommended for production or multiple workers:
  ```bash
  pip install mysql-connector-python
  DATABASE_URL=mysql://user:password@host:3306/hospital
  ```
  Tables are created automatically on first boot.

## Health check
A liveness probe is available at **`GET /healthz`** → `{"status": "ok"}`.
Point your platform's health check there.
