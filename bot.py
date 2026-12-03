import nonebot
from nonebot.adapters.onebot.v12 import Adapter
from nonebot.log import logger


def configure() -> None:
    nonebot.init()
    driver = nonebot.get_driver()
    logger.add(
        "logs/qbot.log",
        level=driver.config.log_level,
        rotation="10 MB",
        retention="14 days",
        encoding="utf-8",
        diagnose=False,
    )
    driver.register_adapter(Adapter)
    nonebot.load_from_toml("pyproject.toml")


if __name__ == "__main__":
    configure()
    nonebot.run()
