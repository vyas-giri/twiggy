# AI usage log

Where AI tools wrote code or text in this repo, what I checked, and what I changed or wrote myself.

| Date | Tool | What it generated | What I checked or rewrote |
|---|---|---|---|
| 22 Dec | Claude Code (Claude Opus 5.5) | FastAPI skeleton (`/health`, `/api/health/db`), settings, DB engine, Dockerfile, `render.yaml`, Vite + React health page, `.gitignore`, `.env.example`, dataset notes | Re-ran the dataset checks: spice is 0–5, not the 1–5 the README claims; restaurant names don't match cuisine. Kept `/health` off the DB so the keep-warm ping doesn't keep Neon awake. Tests pass with warnings as errors. |
