# Security Policy

## Supported Versions

| Version | Supported |
|---------|-----------|
| 2.x     | ✅ |
| 1.x     | ❌ (legacy CLI, archived) |

## Reporting a Vulnerability

If you discover a security vulnerability, **please do not open a public issue.**
Instead, email **aashish@marketdoctorsonline.com** with:

- A description of the vulnerability and its impact
- Steps to reproduce (proof of concept if possible)
- Any suggested remediation

You can expect an initial response within **5 business days**. We will keep you
updated as we investigate and will credit you (if you wish) once a fix ships.

## Security Measures in This Project

This application was hardened during its open-source conversion:

- **No SQL injection** — every query is parameterized via `app/db.py`.
- **No plaintext passwords** — credentials are hashed with Werkzeug (`pbkdf2`).
- **No hardcoded secrets** — all secrets come from environment variables.
- **CSRF protection** on all state-changing form submissions (Flask-WTF).
- **Security headers** — Content-Security-Policy, X-Content-Type-Options,
  X-Frame-Options, Referrer-Policy on every response.
- **Input validation** on all user-supplied data (`app/models.py`).
- **Open-redirect protection** on post-login redirects.
- **HttpOnly / SameSite cookies**, with `Secure` enabled over HTTPS.

## Hardening Checklist for Deployments

- [ ] Set a strong, unique `SECRET_KEY`.
- [ ] Change `ADMIN_USERNAME` and `ADMIN_PASSWORD`.
- [ ] Set `FLASK_ENV=production` and `SESSION_COOKIE_SECURE=true`.
- [ ] Serve over HTTPS behind a reverse proxy.
- [ ] Use a managed database with least-privilege credentials.
