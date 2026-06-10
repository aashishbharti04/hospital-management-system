# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-06-10

The original command-line project was transformed into a professional,
production-ready, open-source application. **All original features were
preserved.**

### Added
- **Flask web dashboard** with patients, doctors and workers management.
- **Dark / light mode** with system preference detection and persistence.
- Responsive layouts (mobile hamburger nav, card-style tables, tablet & desktop).
- Loading states, **skeleton loaders**, empty states, error states and toasts.
- Smooth, accessible animations honouring `prefers-reduced-motion`.
- **JSON REST API** (`/api/...`) and a `/healthz` liveness probe.
- Session **authentication with hashed passwords** and open-redirect protection.
- **SQLite default** with optional MySQL (via `DATABASE_URL`).
- Input validation layer shared by web + CLI.
- Pytest test suite, Ruff config, and GitHub Actions CI.
- Full documentation: README, ARCHITECTURE, FOLDER_STRUCTURE, API, DEPLOYMENT, DEVELOPMENT.
- Open-source scaffolding: LICENSE (MIT), CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, issue/PR templates, `.env.example`, `.gitignore`.
- Professional footer with contact & social links.

### Changed
- **CLI refactored** to share the secure service layer (same features as before).
- Phone numbers stored as text (preserves leading zeros; previously truncated by `int()`).
- Records now use auto-increment IDs.

### Fixed
- 🔒 **SQL injection** in every insert/select (now parameterized).
- 🔒 Removed **hardcoded database credentials** and **plaintext login**.
- 🐛 Doctor & worker search (the original queried a non-existent `p_name` column).
- 🐛 Crashes on non-numeric age/phone input (now validated with friendly errors).
- 🧹 Removed duplicated insert/select blocks and dead/broken code (`table creation.py`).

### Security
- CSRF protection on all forms.
- Security headers: CSP, X-Content-Type-Options, X-Frame-Options, Referrer-Policy.
- Secrets moved to environment variables.

## [1.0.0] - 2025-05-29
### Added
- Original command-line Hospital Management System (MySQL) with login and
  patient/doctor/worker registration, listing and search. Archived under `legacy/`.
