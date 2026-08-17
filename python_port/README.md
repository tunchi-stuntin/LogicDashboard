# LogicDashboard Python Port (FastAPI + PostgreSQL)

This is an initial Python port of the LogicDashboard backend, consolidated to use PostgreSQL. It provides a FastAPI application with basic authentication, user & role management, and core data models. This is a starting point — it mirrors key concepts from the original C# repository and is intended to be extended.

Quick start (development)

1. Copy this repo and switch to the python-port branch.
2. Start PostgreSQL (recommended via docker-compose):
   docker-compose up -d

3. Create & activate a virtualenv, install dependencies:
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

4. Run the app:
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

5. Open API docs:
   http://localhost:8000/docs

Defaults
- PostgreSQL: postgresql://postgres:postgres@db:5432/logicdashboard
- JWT secret: configured in environment or default in config

Notes
- This is an initial port with essential models and endpoints. It intentionally keeps implementations small so you can iterate and extend them (email, scheduler, reporting queries, migrations, tests).
