# Twiggy Genie

Order food safely from Claude, Cursor or Twiggy's own chat, through a remote MCP server with per-user tokens.
Allergen, diet, budget and confirmation rules are enforced in the server's tool layer, not in a prompt.

> Status: day 1 (foundations). Backend and frontend skeletons are deployed; the Commerce API, MCP server and Genie agent come next.

## Live links

| Piece | URL |
|---|---|
| Backend (FastAPI) | _to be added after first Render deploy_ |
| Frontend (Genie) | _to be added after first Vercel deploy_ |

## Repository layout

```
backend/    FastAPI service: Commerce API, MCP server (/mcp), Genie agent
frontend/   Vite + React chat UI, deployed on Vercel
data/       Organisers' dataset (restaurants, dishes, intents), unchanged
docs/       Notes, including DATASET_NOTES.md
render.yaml Render blueprint for the backend
```

## Local setup

Requires [uv](https://docs.astral.sh/uv/) and Node 20+.

**Backend**

```bash
cd backend
cp .env.example .env          # then paste your Neon connection string
uv sync
uv run uvicorn app.main:app --reload --port 8000
uv run pytest
```

**Frontend**

```bash
cd frontend
cp .env.example .env          # VITE_API_BASE_URL=http://localhost:8000
npm install
npm run dev                   # http://localhost:5173
```

**Backend in Docker** (the same image Render runs)

```bash
docker build -f backend/Dockerfile -t twiggy-backend .
docker run --rm -p 8000:8000 --env-file backend/.env twiggy-backend
```

## Health endpoints

- `GET /health`: liveness, never touches the database. Used by Render's health check and the keep-warm ping.
- `GET /api/health/db`: runs `select version()` against Postgres. For manual checks.

## Stack

FastAPI · SQLAlchemy 2 + psycopg 3 · Postgres on Neon · Render (Docker, Singapore) · Vite + React on Vercel.

## AI usage

See [AI_USAGE.md](AI_USAGE.md).
