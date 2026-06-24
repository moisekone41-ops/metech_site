# AGENTS.md

## Cursor Cloud specific instructions

This is a single Django 6 corporate website ("ME-TECH SARL", French content) backed by a
file-based SQLite database. There is no Node/frontend build step and no external services
(no Postgres/Redis). The Django dev server is the only service needed to run the product
end-to-end.

### Environment

- Python 3.12. Dependencies are installed into a virtualenv at `.venv/` by the startup
  update script. Use that interpreter directly: `.venv/bin/python`, `.venv/bin/pip`.
- A local `.env` (gitignored) is required for dev. If missing, create it from `.env.example`
  (`cp .env.example .env`). It sets `DJANGO_DEBUG=True` and `DJANGO_ALLOWED_HOSTS`, which the
  custom loader in `config/settings.py` reads. Without `DJANGO_DEBUG=True`, static files are
  not served by `runserver` and HTTPS redirects are enabled.
- The SQLite DB (`db.sqlite3`) is gitignored. Run `.venv/bin/python manage.py migrate` after
  a fresh checkout (the update script does not run migrations).

### Run / test / build

- Run dev server: `.venv/bin/python manage.py runserver 0.0.0.0:8000` (pages at `/`,
  `/services/`, `/a-propos/`, `/realisations/`, `/contact/`; admin at `/admin/`).
- System check: `.venv/bin/python manage.py check`.
- Tests: `.venv/bin/python manage.py test` (note: `pages/tests.py` is currently an empty
  placeholder, so 0 tests run).
- "Build" (prod-style, optional): `./build.sh` runs `collectstatic` + `migrate`; production
  is served via `gunicorn config.wsgi:application`.
- Admin access: create a superuser with `.venv/bin/python manage.py createsuperuser` to view
  submitted contact messages (`ContactMessage`) under `/admin/`.
