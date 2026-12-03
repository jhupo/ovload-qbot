# ovload-qbot

The official QQ bot for [ovload.com](https://ovload.com), built with NoneBot2 and OneBot V12. It loads UniAgent, Knowledge, and UniPerm at startup.

## Quick start

Install [uv](https://docs.astral.sh/uv/), then run these commands from the repository root. On Windows, use `Copy-Item .env.example .env` for the copy step.

```sh
cp .env.example .env
uv sync --locked
uv run nb orm upgrade
uv run python bot.py
```

Connect a QQ-capable OneBot V12 bridge to `ws://127.0.0.1:8080/onebot/v12/ws`. The bridge handles the QQ login.

## Docker deployment

Copy `.env.example` to `.env`, then run `docker compose up --build -d`. The container applies database migrations before starting the bot. SQLite data persists in `data/`. Read live output with `docker compose logs -f bot` or open `logs/qbot.log`. File logs rotate at 10 MB and are retained for 14 days.

When using Knowledge embeddings in Docker, set `KNOWLEDGE_EMBEDDER.base_url` in the JSON profile to an Ollama address reachable from the container.

See the [setup guide](docs/setup.md) for plugin settings and the [contributing guide](CONTRIBUTING.md) for local development. This project uses the [MIT license](LICENSE).
