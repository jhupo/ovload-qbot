# Configuration

Copy `.env.example` to `.env` before running migrations or starting the bot. The template selects SQLite, stores databases under `data/`, and listens on the loopback interface. Run `uv run nb orm upgrade` after updating plugins that ship migrations.

## Included plugins

The local SQLite profile runs versioned migrations explicitly and uses ORM schema synchronization at startup. This works around differences between upstream migration index names and model metadata.

| Plugin | Command | Purpose |
| --- | --- | --- |
| [UniAgent](https://github.com/jhupo/nonebot-plugin-uniagent) | `/agent` | Manage agents, sessions, and routing. Configure your model provider before running an agent. |
| [Knowledge](https://github.com/jhupo/nonebot-plugin-knowledge) | `/kb` | Manage and search knowledge bases. The example embedding profile uses local Ollama with `nomic-embed-text`. Run Ollama and pull that model before indexing, or configure another embedding provider. |
| [UniPerm](https://github.com/jhupo/nonebot-plugin-uniperm) | `/perm` | Manage roles and permissions. Set `SUPERUSERS` in your local configuration to grant administrative access. |

## OneBot connection

Configure the QQ bridge to connect to `ws://127.0.0.1:8080/onebot/v12/ws` after startup. The bot registers the V12 adapter from the [official NoneBot OneBot distribution](https://github.com/nonebot/adapter-onebot).
