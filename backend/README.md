# CareerPilot — Backend

FastAPI application with SQLAlchemy and SQLite.

## Structure

```
backend/
├── app/
│   ├── api/          # Route modules (not wired yet)
│   ├── core/         # Settings and shared config
│   ├── db/           # Engine, session, Base
│   ├── models/       # SQLAlchemy models
│   ├── schemas/      # Pydantic schemas
│   └── main.py       # FastAPI application entrypoint
├── requirements.txt
└── Dockerfile
```

## Prerequisites

- Python 3.12+
- pip

## Setup

```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
```

## Run locally

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open http://localhost:8000/docs for the auto-generated OpenAPI UI (no routes registered yet).

## Run with Docker

From the repository root:

```bash
docker compose up backend
```

## Environment variables

| Variable       | Default                  | Description        |
| -------------- | ------------------------ | ------------------ |
| `DATABASE_URL` | `sqlite:///./careerpilot.db` | SQLAlchemy URL |
| `APP_NAME`     | `CareerPilot`            | Application title  |
| `DEBUG`        | `true`                   | Debug mode         |

## Next steps

- Add SQLAlchemy models under `app/models/`
- Add Pydantic schemas under `app/schemas/`
- Register routers from `app/api/` in `app/main.py`
