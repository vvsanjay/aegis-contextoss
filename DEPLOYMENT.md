# Local setup and deployment status

Aegis × ContextOS is a proof of concept. This guide describes the checked-in configuration and the gaps that need to be resolved before claiming a reproducible deployment.

## Checkout

```bash
git clone https://github.com/vvsanjay/aegis-contextoss.git
cd aegis-contextoss
```

## Backend configuration

The backend settings in [backend/app/config.py](backend/app/config.py) require:

```dotenv
POSTGRES_SERVER=localhost
POSTGRES_USER=postgres
POSTGRES_PASSWORD=replace-with-your-local-database-password
POSTGRES_DB=aegis
DATABASE_URL=postgresql://postgres:replace-with-your-local-database-password@localhost:5432/aegis
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=replace-with-a-locally-generated-random-secret
```

Create `backend/.env` and adapt these values to your local PostgreSQL and Redis services. The checked-in `backend/.env.example` uses Docker service names; use `db` and `redis` only from containers on the matching Compose network.

## Local backend sequence

With PostgreSQL and Redis available and configuration supplied:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
alembic upgrade head
python -m uvicorn app.main:app --reload --port 8000
```

The intended documentation endpoint is `http://localhost:8000/docs`. The embedding model may need an initial download. Database migration and startup should be checked in a clean environment; this guide does not assert that they have passed.

## Local frontend sequence

In a separate terminal, from the repository root:

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

The frontend expects `VITE_API_URL=http://localhost:8000/api/v1`. The intended development URL is `http://localhost:5173`.

## Compose configuration

The development file is [infrastructure/docker-compose.yml](infrastructure/docker-compose.yml). It defines PostgreSQL, Redis, API, worker, and frontend services.

The intended command is:

```bash
docker compose -f infrastructure/docker-compose.yml up --build
```

Before using it, reconcile these known gaps:

- API and worker containers need all required backend settings, not only the database URL.
- The worker needs a secret key as well as the required PostgreSQL fields.
- Add an explicit migration/startup sequence and database readiness handling.
- Verify frontend-to-API CORS and response-shape interoperability.
- Verify dependency installation and the backend base image in a clean build.
- Validate the production Compose and Nginx configuration separately.

The presence of Compose and production files does not establish a working hosted service.

## Background processing and optional modules

The worker command in development Compose is:

```bash
celery -A app.tasks.celery_app worker --loglevel=info
```

The API drift-calculation endpoint currently calls the service directly. Queue dispatch, periodic scheduling, and separate agent/crypto module packaging require additional implementation.

## Before publishing a demo

Complete a clean build, migrations, authenticated project creation, drift calculation, event rendering, and a worker job. Record the environment and commands that passed. Publish a demo URL only after verifying that it serves this application.

For implementation boundaries, see [README.md](README.md) and [docs/architecture.md](docs/architecture.md).
