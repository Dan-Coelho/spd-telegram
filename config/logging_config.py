import sys
from pathlib import Path

from loguru import logger

from config.settings import settings


def setup_logging() -> None:
    Path("logs").mkdir(exist_ok=True)
    logger.remove()
    logger.add(
        sys.stdout,
        level=settings.log_level,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {module}:{line} — {message}",
    )
    logger.add(
        "logs/app.log",
        level=settings.log_level,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {module}:{line} — {message}",
        rotation="1 day",
        retention="7 days",
    )
