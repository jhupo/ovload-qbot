import unittest

import nonebot

from bot import configure


class StartupTest(unittest.IsolatedAsyncioTestCase):
    async def test_configured_integrations(self):
        configure()
        plugins = {plugin.name for plugin in nonebot.get_loaded_plugins()}
        self.assertTrue({"uniagent", "knowledge", "uniperm"} <= plugins, plugins)
        self.assertEqual(set(nonebot.get_adapters()), {"OneBot V12"})
        app = nonebot.get_app()
        async with app.router.lifespan_context(app):
            self.assertIn("/onebot/v12/ws", {route.path for route in app.routes})
