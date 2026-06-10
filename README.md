<div align="center">

![Hospital Management System](docs/screenshots/banner.svg)

# 🏥 Hospital Management System

**A modern, secure, open-source Hospital Management System** — a Flask web dashboard **and** a command-line interface that share one validated, injection-safe service layer.

[![CI](https://github.com/aashishbharti04/hospital-management-system/actions/workflows/ci.yml/badge.svg)](https://github.com/aashishbharti04/hospital-management-system/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000.svg?logo=flask)](https://flask.palletsprojects.com/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-0ea5e9.svg)](CONTRIBUTING.md)

</div>

---

## 📖 Project Overview

The Hospital Management System helps a hospital register and manage its **patients**, **doctors**, and **workers** from a single place. It began life as a classic command-line school project and has been transformed into a production-ready, open-source application with a polished web dashboard — **without losing a single original feature**.

It ships with:

- A **web dashboard** (Flask + server-rendered templates) with **dark/light mode**, responsive layout, loading/skeleton/empty/error states and smooth animations.
- A refactored **command-line interface** that mirrors the original workflow.
- A small **JSON REST API**.
- **SQLite by default** (zero configuration) with optional **MySQL** for production.

> 🩺 **This project is open source and available for educational, learning, and community contributions.**

---

## ✨ Features

| Area | Highlights |
|------|-----------|
| **Records** | Register & list patients, doctors and workers; case-insensitive partial search; delete records |
| **Dashboard** | Live, animated summary counters and quick actions |
| **Auth** | Session login with **hashed passwords** (no more plaintext), open-redirect protection |
| **Security** | Parameterized SQL (no injection), CSRF protection, security headers, input validation, env-based secrets |
| **UI/UX** | Dark & light themes, fluid typography, skeleton loaders, toasts, empty & error states, micro-animations |
| **Responsive** | Mobile hamburger nav, card-style tables on small screens, tablet & desktop layouts |
| **Accessibility** | Semantic HTML, skip link, ARIA labels, visible focus rings, `prefers-reduced-motion` support |
| **SEO** | Meta description, Open Graph/Twitter tags, canonical URL, descriptive titles |
| **Interfaces** | Web dashboard **and** CLI **and** REST API, all on one shared service layer |
| **Quality** | Pytest suite, Ruff linting, GitHub Actions CI |

---

## 🖼️ Screenshots

> Built from the project's real design tokens. Run the app locally to see them live and interactive.

| Login | Dashboard (Dark) |
|:---:|:---:|
| ![Login](docs/screenshots/login.svg) | ![Dashboard](docs/screenshots/dashboard.svg) |

| Patients (Light) | Mobile |
|:---:|:---:|
| ![Patients](docs/screenshots/patients.svg) | <img src="docs/screenshots/mobile.svg" width="240" alt="Mobile view" /> |

---

## 🚀 Installation Guide

### Prerequisites
- **Python 3.10+**
- `pip` and `venv`

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/aashishbharti04/hospital-management-system.git
cd hospital-management-system

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create your environment file
cp .env.example .env        # Windows: copy .env.example .env

# 5. (Optional) Seed sample data
python seed.py

# 6. Run the web app
python run.py
```

Open **http://127.0.0.1:5000** and sign in with the default credentials:

```
Username: admin
Password: admin123
```

> ⚠️ **Change `ADMIN_USERNAME` / `ADMIN_PASSWORD` in your `.env` before any real use.**

---

## 📘 Usage Guide

### Web dashboard
1. **Log in** at `/login`.
2. The **Dashboard** shows live counts of patients, doctors and workers.
3. Open **Patients / Doctors / Workers** to register new records (with inline validation) and search by name.
4. Toggle **dark/light mode** from the navbar (your choice is remembered).

### Command-line interface
```bash
python -m cli.main
```
Log in, then choose from the menu to register, list, or search records — the same operations as the web app, on the same database.

### REST API (selected endpoints)
```bash
GET  /api/stats            # counts of each entity
GET  /api/patients?q=asha  # list/search
POST /api/patients         # create (JSON body)
```
See [docs/API.md](docs/API.md) for the full reference.

---

## ⚙️ Configuration Guide

All configuration is via environment variables (see [`.env.example`](.env.example)):

| Variable | Default | Description |
|----------|---------|-------------|
| `FLASK_ENV` | `development` | `development` \| `production` \| `testing` |
| `SECRET_KEY` | _dev fallback_ | Session/CSRF signing key — **set a strong value in production** |
| `DATABASE_URL` | `sqlite:///hospital.db` | SQLite path or `mysql://user:pass@host:port/db` |
| `ADMIN_USERNAME` | `admin` | Seeded admin username |
| `ADMIN_PASSWORD` | `admin123` | Seeded admin password |
| `HOST` / `PORT` | `127.0.0.1` / `5000` | Web server bind address |
| `SESSION_COOKIE_SECURE` | `false` | Set `true` when serving over HTTPS |

### Switching to MySQL
```bash
pip install mysql-connector-python
# in .env:
DATABASE_URL=mysql://root:password@localhost:3306/hospital
```
The schema is created automatically on first run.

---

## ☁️ Deployment Guide

A production-ready WSGI entry point is provided (`run:app`). Quick start:

```bash
# Linux / macOS
gunicorn "run:app" --bind 0.0.0.0:8000

# Windows
waitress-serve --port=8000 run:app
```

Full instructions for **Render, Railway, Docker, and a generic VPS** live in **[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)**.

---

## 🤝 Contributing Guide

Contributions are warmly welcome! Please read **[CONTRIBUTING.md](CONTRIBUTING.md)** and our **[Code of Conduct](CODE_OF_CONDUCT.md)**.

```bash
pip install -r requirements-dev.txt
ruff check .      # lint
pytest            # test
```

---

## ❓ FAQ

<details>
<summary><b>Do I need MySQL to run this?</b></summary>
No. The app uses a zero-config SQLite file by default. MySQL is optional for production.
</details>

<details>
<summary><b>Where did the original CLI go?</b></summary>
It was refactored, not removed. Run <code>python -m cli.main</code>. The original scripts are archived under <code>legacy/</code> for reference.
</details>

<details>
<summary><b>Is it safe to use the default admin password?</b></summary>
Only for local testing. Always change <code>ADMIN_USERNAME</code>/<code>ADMIN_PASSWORD</code> and set a strong <code>SECRET_KEY</code> before deploying.
</details>

<details>
<summary><b>How do I reset the database?</b></summary>
Delete the <code>hospital.db</code> file and restart — the schema and default admin are recreated automatically.
</details>

---

## 📄 License Information

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

## 📬 Contact & Connect

**Aashish Bharti**

- ✉️ Email: [aashish@marketdoctorsonline.com](mailto:aashish@marketdoctorsonline.com)
- 💼 LinkedIn: [aashana1012](https://in.linkedin.com/in/aashana1012)
- 🐙 GitHub: [@aashishbharti04](https://github.com/aashishbharti04)
- ▶️ YouTube: [@CodeWithAsur](https://www.youtube.com/@CodeWithAsur)
- 📸 Instagram: [@asurwave1012](https://www.instagram.com/asurwave1012?igsh=ZDBlY2NtczJ5cmMw)

---

<div align="center">

© 2026 Hospital Management System. All rights reserved.

Built with ❤️ for learning and the community.

</div>
