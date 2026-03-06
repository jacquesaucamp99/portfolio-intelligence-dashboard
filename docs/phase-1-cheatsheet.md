
# Phase 1 Development Cheat Sheet

Quick reference for running and managing the **Portfolio Intelligence Dashboard** development environment.

This cheat sheet covers:

- starting and stopping the local environment
- backend commands
- frontend commands
- Docker database commands
- Alembic migration workflow
- environment variables
- common sanity checks

---

# Project Overview

Project structure:

```
portfolio-intelligence-dashboard/
  frontend/
  backend/
  docs/
  sample-data/
  docker-compose.yml
  README.md
```

Stack:

- Frontend: React + TypeScript + Vite + Tailwind
- Backend: FastAPI + SQLAlchemy
- Database: PostgreSQL (Docker)
- Migrations: Alembic

---

# Typical Development Workflow

You will normally run **three processes**.

### Terminal 1 — Database

Start PostgreSQL container:

```bash
docker compose up -d
```

Check containers:

```bash
docker ps
```

---

### Terminal 2 — Backend

```
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

API docs:

```
http://127.0.0.1:8000/docs
```

---

### Terminal 3 — Frontend

```
cd frontend
npm run dev
```

Frontend runs at:

```
http://localhost:5173
```

---

# Python Virtual Environment (.venv)

Used **only for backend work**.

Activate:

Mac/Linux

```bash
cd backend
source .venv/bin/activate
```

Windows PowerShell

```powershell
cd backend
.venv\Scripts\Activate.ps1
```

Deactivate:

```bash
deactivate
```

Frontend development does **not** require the Python venv.

---

# Backend Commands

Install dependencies:

```bash
pip install -r requirements.txt
```

Run development server:

```bash
uvicorn app.main:app --reload
```

Health check endpoints:

```
/health
/health/db
```

Benchmarks endpoint:

```
/benchmarks
```

---

# Frontend Commands

Install dependencies:

```bash
npm install
```

Run dev server:

```bash
npm run dev
```

Build production version:

```bash
npm run build
```

Preview production build:

```bash
npm run preview
```

---

# Docker / PostgreSQL

Start database:

```bash
docker compose up -d
```

Stop database:

```bash
docker compose down
```

View logs:

```bash
docker compose logs
```

View Postgres logs:

```bash
docker compose logs postgres
```

Check running containers:

```bash
docker ps
```

⚠️ Do NOT run:

```bash
docker compose down -v
```

This deletes the database volume.

---

# Database Connection

Local PostgreSQL credentials:

Host:

```
localhost
```

Port:

```
5432
```

Database:

```
portfolio_dashboard
```

User:

```
postgres
```

Password:

```
postgres
```

Can be accessed through:

- backend application
- DBeaver
- Alembic migrations

---

# Alembic Migrations

Alembic manages **database schema changes**.

Location:

```
backend/alembic/
```

---

### Create migration from model changes

```
cd backend
alembic revision --autogenerate -m "describe change"
```

Example:

```
alembic revision --autogenerate -m "create holdings table"
```

---

### Apply migrations

```
alembic upgrade head
```

---

### Rollback last migration

```
alembic downgrade -1
```

---

### Show current version

```
alembic current
```

---

### Show migration history

```
alembic history
```

---

# Benchmark Seeding

Seed script inserts default benchmarks such as:

- SPY
- VT
- URTH

Run seed script:

```
cd backend
python -m app.scripts.seed_benchmarks
```

Run this if:

- database was reset
- migrations were reapplied
- benchmarks table is empty

---

# Environment Variables

## Backend `.env`

```
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/portfolio_dashboard
FINNHUB_API_KEY=
APP_ENV=development
```

## Frontend `.env`

```
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Do not commit `.env` files.

Commit `.env.example` instead.

---

# End of Day Shutdown

1. Commit work

```
git add .
git commit -m "feat: describe today's work"
git push
```

2. Stop frontend

```
CTRL + C
```

3. Stop backend

```
CTRL + C
```

4. Stop database

```
docker compose down
```

---

# Daily Startup Checklist

1. Start database

```
docker compose up -d
```

2. Start backend

```
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload
```

3. Start frontend

```
cd frontend
npm run dev
```

4. Verify system

Frontend loads

Backend `/health` works

Backend `/benchmarks` returns data

---

# Phase 1 Outcome

Phase 1 is complete when:

- frontend and backend run locally
- backend connects to PostgreSQL
- migrations run successfully
- benchmark data exists
- frontend fetches benchmark data from backend

At this point the system has a **working full‑stack foundation**, ready for portfolio CRUD and analytics features in Phase 2.