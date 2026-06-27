# CareerPilot

Production-oriented monorepo skeleton for the CareerPilot application.

## Stack

| Layer    | Technologies                          |
| -------- | ------------------------------------- |
| Backend  | Python, FastAPI, SQLAlchemy, SQLite   |
| Frontend | React, TypeScript, Vite, Tailwind CSS |
| DevOps   | Docker Compose                        |

## Project structure

```
careerpilot/
├── backend/          # FastAPI application
├── frontend/         # React SPA
├── docker-compose.yml
└── README.md
```

## Quick Compose (recommended)

From the repository root:

```bash
docker compose up --build
```

| Service  | URL                   |
| -------- | --------------------- |
| Frontend | http://localhost:5173 |
| Backend  | http://localhost:8000 |

## Local development

Run each service independently — see the README in each directory:

- [backend/README.md](./backend/README.md)
- [frontend/README.md](./frontend/README.md)

## Status

This repository contains project scaffolding only. Business logic and API endpoints are not implemented yet.
