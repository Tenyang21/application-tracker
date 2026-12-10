# Application Tracker

A full-stack app for tracking job applications: where you applied, what stage each one is at, and upcoming phone screens and interviews. The dashboard shows your totals, reply rate and rejections.

**Status:** in active development. Authentication is complete; application CRUD and the dashboard API are in progress.

## Tech stack

- **Backend:** Python, FastAPI, SQLAlchemy, PostgreSQL, Pydantic
- **Auth:** JWT (PyJWT), argon2 password hashing (pwdlib)
- **Frontend:** Next.js, TypeScript, Tailwind CSS, shadcn/ui

## Features

### Working now
- User registration with email validation and duplicate-email checks (409 Conflict)
- Login that returns a signed JWT access token with an expiry
- Passwords hashed with argon2 and never returned in API responses
- A reusable `get_current_user` dependency that verifies the token and loads the user, for protecting routes
- Configuration loaded from environment variables with `pydantic-settings`
- Frontend dashboard UI (applications table, filters, stats cards, upcoming events), currently running on mock data

### In progress
- [ ] CRUD endpoints for applications (create, list, update, delete), scoped to the logged-in user
- [ ] Dashboard endpoint that aggregates total applications, reply rate and rejections
- [ ] Upcoming events endpoint (phone screens and interviews)
- [ ] Connect the frontend to the FastAPI backend
- [ ] Tests (pytest)
- [ ] Docker setup and deployment

## Project structure

```
backend/
  app/
    api/        # route handlers (auth, applications) and dependencies
    core/       # settings and security (hashing, JWT)
    models/     # SQLAlchemy models
    schemas/    # Pydantic request/response schemas
    db.py       # database engine and session
    main.py     # FastAPI app
frontend/       # Next.js app
```

## Running locally

### Backend

Requirements: Python 3.10+ and PostgreSQL.

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a database, then copy the example env file and fill in your values:

```bash
cp .env.example .env
```

Generate a secret key for `SECRET_KEY`:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Create the tables, then start the server:

```bash
python -c "from app.db import Base, engine; import app.models.user; Base.metadata.create_all(bind=engine)"
uvicorn app.main:app --reload
```

The interactive API docs are at http://localhost:8000/docs.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Then open http://localhost:3000.

## API

| Method | Endpoint         | Description                     | Auth |
|--------|------------------|---------------------------------|------|
| POST   | `/auth/register` | Create an account               | No   |
| POST   | `/auth/login`    | Log in and receive a JWT        | No   |

Application endpoints will be added here as they are completed.
