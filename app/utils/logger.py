"""日志配置与工具。"""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from typing import Optional

from app.utils.request_id import get_request_id


def _resolve_level(level: str, debug: bool) -> int:
    if debug:
        return logging.DEBUG
    return logging.getLevelName(level.upper())


def setup_logging(
    debug: bool = False,
    level: str = "INFO",
    log_to_console: bool = True,
    log_file: str = "",
    max_bytes: int = 10 * 1024 * 1024,
    backup_count: int = 5,
) -> None:
    resolved_level = _resolve_level(level, debug)
    logger = logging.getLogger()
    logger.setLevel(resolved_level)

    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s [request_id=%(request_id)s] - %(message)s"
    )

    # Clear existing handlers to avoid duplicate logs in reload
    logger.handlers.clear()

    if log_to_console:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(resolved_level)
        console_handler.setFormatter(formatter)
        console_handler.addFilter(RequestIdFilter())
        logger.addHandler(console_handler)

    if log_file:
        file_handler = RotatingFileHandler(
            log_file, maxBytes=max_bytes, backupCount=backup_count
        )
        file_handler.setLevel(resolved_level)
        file_handler.setFormatter(formatter)
        file_handler.addFilter(RequestIdFilter())
        logger.addHandler(file_handler)


class RequestIdFilter(logging.Filter):
    """给每条日志附加 request_id。"""

    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = get_request_id() or "-"
        return True
