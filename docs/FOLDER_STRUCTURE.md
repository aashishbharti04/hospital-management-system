# Folder Structure

```
hospital-management-system/
├── app/                          # Flask application package
│   ├── __init__.py               # App factory (config, DB, CSRF, blueprints, headers)
│   ├── config.py                 # Environment-driven configuration
│   ├── db.py                     # Parameterized DB layer (SQLite | MySQL)
│   ├── models.py                 # Domain dataclasses + validation
│   ├── services.py               # HospitalService + AuthService (shared logic)
│   ├── routes/                   # HTTP controllers (blueprints)
│   │   ├── auth.py               #   /login, /logout, @login_required
│   │   ├── main.py               #   dashboard, /healthz
│   │   ├── entities.py           #   patients/doctors/workers (DRY)
│   │   └── api.py                #   JSON REST API
│   ├── templates/                # Jinja2 templates
│   │   ├── base.html             #   layout, SEO, theme bootstrap
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── entity.html           #   shared list/form/search page
│   │   ├── errors/               #   404, 500
│   │   └── partials/             #   nav, footer, flash, icons
│   └── static/                   # Front-end assets
│       ├── css/main.css          #   design system (tokens, dark/light, responsive)
│       ├── js/app.js             #   progressive enhancement
│       └── img/favicon.svg
│
├── cli/
│   └── main.py                   # Refactored command-line interface
│
├── tests/                        # Pytest suite
│   ├── conftest.py               #   fixtures (app, client, service, auth_client)
│   ├── test_models.py            #   validation rules
│   ├── test_services.py          #   service-layer behaviour + regressions
│   └── test_routes.py            #   web/auth/security/API
│
├── docs/                         # Documentation
│   ├── ARCHITECTURE.md
│   ├── FOLDER_STRUCTURE.md
│   ├── API.md
│   ├── DEPLOYMENT.md
│   ├── DEVELOPMENT.md
│   └── screenshots/              # README imagery (SVG)
│
├── legacy/                       # Original scripts, archived for reference
│   └── original/
│
├── .github/                      # Community health + automation
│   ├── ISSUE_TEMPLATE/           #   bug report, feature request, config
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/ci.yml          #   lint, test, build, deploy-ready checks
│
├── run.py                        # Web entry point (dev server + WSGI `app`)
├── seed.py                       # Sample data loader
├── requirements.txt              # Runtime dependencies
├── requirements-dev.txt          # + testing & linting
├── pyproject.toml                # Project metadata, Ruff & Pytest config
├── .env.example                  # Documented environment template
├── .gitignore
├── LICENSE                       # MIT
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
└── SECURITY.md
```

## Conventions
- **Business logic** lives in `app/services.py`, never in routes or templates.
- **SQL** lives only in `app/db.py` / `app/services.py`, always parameterized.
- **Validation** lives in `app/models.py` and is reused by every interface.
- **Templates** are composed from small partials to avoid duplication.
