# Contributing to Hospital Management System

First off — thank you for taking the time to contribute! 🎉 This project is open for educational, learning, and community contributions, and every improvement helps.

## 📋 Table of Contents
- [Code of Conduct](#code-of-conduct)
- [Ways to Contribute](#ways-to-contribute)
- [Development Setup](#development-setup)
- [Project Structure](#project-structure)
- [Coding Standards](#coding-standards)
- [Commit Messages](#commit-messages)
- [Pull Request Process](#pull-request-process)

## Code of Conduct
This project and everyone participating in it is governed by our [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold it.

## Ways to Contribute
- 🐛 **Report bugs** using the [bug report template](.github/ISSUE_TEMPLATE/bug_report.md).
- 💡 **Suggest features** using the [feature request template](.github/ISSUE_TEMPLATE/feature_request.md).
- 📝 **Improve documentation** — even fixing a typo is valuable.
- 🔧 **Submit code** via pull requests.

## Development Setup

```bash
git clone https://github.com/aashishbharti04/hospital-management-system.git
cd hospital-management-system

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1

pip install -r requirements-dev.txt
cp .env.example .env

python seed.py        # optional sample data
python run.py         # web app at http://127.0.0.1:5000
```

See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) for a deeper guide.

## Project Structure
A quick map lives in [docs/FOLDER_STRUCTURE.md](docs/FOLDER_STRUCTURE.md) and the design rationale in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Coding Standards
- **Lint** with Ruff: `ruff check .` (and `ruff check --fix .` to auto-fix).
- **Test** with Pytest: `pytest`. New behaviour should come with a test.
- Keep the **service layer** (`app/services.py`) the single source of truth — both the web app and the CLI depend on it.
- **Never** build SQL with string concatenation. Always use parameterized queries via `app/db.py`.
- Match the existing style: type hints, small functions, clear names, comments only where they add value.

Before opening a PR, make sure both pass:
```bash
ruff check .
pytest
```

## Commit Messages
We loosely follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add patient export to CSV
fix: correct doctor search column
docs: clarify MySQL setup
test: cover phone validation edge cases
refactor: extract entity metadata
```

## Pull Request Process
1. Fork the repo and create a branch: `git checkout -b feat/my-feature`.
2. Make your changes; add/update tests and docs.
3. Ensure `ruff check .` and `pytest` pass.
4. Fill out the [pull request template](.github/PULL_REQUEST_TEMPLATE.md).
5. Link any related issues and request a review.

We aim to review PRs promptly. Thanks again for contributing! 💙
