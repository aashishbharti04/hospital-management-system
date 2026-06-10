# Development Setup Guide

## Prerequisites
- Python **3.10+**
- Git

## 1. Clone & create a virtual environment

```bash
git clone https://github.com/aashishbharti04/hospital-management-system.git
cd hospital-management-system

python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate
```

## 2. Install dependencies

```bash
pip install -r requirements-dev.txt   # runtime + tests + linting
cp .env.example .env                   # Windows: copy .env.example .env
```

## 3. Run the app

```bash
python seed.py        # optional: sample data
python run.py         # web app  → http://127.0.0.1:5000
python -m cli.main    # the CLI
```

Default login: `admin` / `admin123`.

## 4. Tests & linting

```bash
pytest                       # run the test suite
pytest --cov=app             # with coverage
ruff check .                 # lint
ruff check --fix .           # auto-fix
```

Both must pass before opening a PR; CI runs them on Python 3.10–3.12.

## 5. Common tasks

| Task | How |
|------|-----|
| Reset the database | delete `hospital.db` and restart |
| Use MySQL locally | `pip install mysql-connector-python` and set `DATABASE_URL=mysql://...` |
| Add a new entity field | update `app/models.py`, `app/db.py` schema, `app/services.py`, the template |
| Change theme colours | edit the design tokens at the top of `app/static/css/main.css` |

## Code style
- Type hints on public functions; small, single-purpose functions.
- Keep business logic in `app/services.py`.
- All SQL parameterized through `app/db.py`.
- Comments only where they explain *why*, not *what*.

## Project layout
See [FOLDER_STRUCTURE.md](FOLDER_STRUCTURE.md) and [ARCHITECTURE.md](ARCHITECTURE.md).

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| `RuntimeError: SECRET_KEY` / CSRF errors | Ensure `.env` exists and `SECRET_KEY` is set |
| Unicode error in the CLI on Windows | Already handled; ensure you're on the bundled entry point |
| MySQL import error | `pip install mysql-connector-python` |
| Port already in use | Set `PORT` in `.env` or stop the other process |
