# Contributing

Follow the [setup guide](README.md#quick-start) to install the locked dependencies. The source layout follows the NoneBot CLI simple application template with local plugins under `qbot/plugins/`. The additional `qbot/builtins/` directory holds plugins shipped with the bot. Each plugin can be a Python module or a package containing `__init__.py`. Use distinct module names across both directories. Restart the bot to discover new plugins.

Run the same startup checks as CI from the repository root after database migrations.

```sh
uv run python -m unittest discover -s tests
```
