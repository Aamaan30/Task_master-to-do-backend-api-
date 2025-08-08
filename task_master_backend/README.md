# Task Master Backend

FastAPI + SQLAlchemy 2.0 (async) + Pydantic v2 + JWT (access/refresh) + Pagination/Filters + Alembic.

## Quick Start

```bash
python -m venv .venv && source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt

# Optional: set a DB (defaults to SQLite aiosqlite)
export DATABASE_URL="sqlite+aiosqlite:///./task_master.db"
export JWT_SECRET_KEY="super-secret-change-me"

# Run dev server
uvicorn main:app --reload
```

OpenAPI docs: http://localhost:8000/docs

## Auth
- POST /auth/register { email, password }
- POST /auth/login { email, password } -> returns { access_token, refresh_token }
- POST /auth/refresh { refresh_token }

Use the `Authorization: Bearer <access_token>` header for protected routes.

## Todos
- GET /todos?is_completed=true&due_before=2025-12-31T00:00:00&search=foo&limit=20&offset=0
- POST /todos
- PUT /todos/{id}
- DELETE /todos/{id}

## Alembic Migrations

```bash
# Initialize DB schema
alembic upgrade head

# Create a new migration after changing models
alembic revision -m "your message" --autogenerate
alembic upgrade head
```
