FROM ghcr.io/astral-sh/uv:0.10.12 AS uv
FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates \
    && rm -rf /var/lib/apt/lists/*
COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /app
ENV UV_PYTHON_DOWNLOADS=never PYTHONUNBUFFERED=1 PATH="/app/.venv/bin:$PATH"
COPY pyproject.toml uv.lock .python-version README.md ./
RUN uv sync --locked --no-dev --no-cache
COPY bot.py ./
COPY qbot/ ./qbot/
RUN mkdir -p data logs
EXPOSE 8080
CMD ["sh", "-ec", "nb orm upgrade && exec python bot.py"]
