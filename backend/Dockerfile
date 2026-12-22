# Build context is the repo root (so the image can include data/ for seeding):
#   docker build -f backend/Dockerfile -t twiggy-backend .
FROM python:3.13-slim

COPY --from=ghcr.io/astral-sh/uv:0.9.9 /uv /bin/uv

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never

WORKDIR /srv/backend

# Dependencies first, so code changes don't invalidate this layer.
COPY backend/pyproject.toml backend/uv.lock backend/.python-version ./
RUN uv sync --frozen --no-dev --no-install-project

COPY backend/app ./app
COPY data /srv/data

ENV PATH="/srv/backend/.venv/bin:$PATH" \
    DATA_DIR=/srv/data

RUN useradd --create-home appuser
USER appuser

# Render injects PORT (default 10000). --proxy-headers makes redirects and URLs use https behind Render's proxy.
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000} --proxy-headers --forwarded-allow-ips='*'"]
