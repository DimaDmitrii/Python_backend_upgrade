import logging
import sys
from loguru import logger


class InterceptHandler(logging.Handler):
    """
    Перехватывает стандартные логи logging (Django, DRF, MySQL)
    и прокидывает их в Loguru
    """

    def emit(self, record):
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        frame, depth = logging.currentframe(), 2
        while frame and frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1

        logger.opt(
            depth=depth,
            exception=record.exc_info
        ).log(level, record.getMessage())


def add_default_request_id(record):
    record["extra"].setdefault("request_id", "-")
    return record

def setup_logging():
    logger.remove()

    logger.configure(patcher=add_default_request_id)

    log_format = (
        "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
        "<level>{level}</level> | "
        "req_id={extra[request_id]} | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
        "{message}"
    )

    logger.add(
        sys.stdout,
        level="DEBUG",
        format=log_format,
        enqueue=True,
        backtrace=True,
        diagnose=True,
    )

    logger.add(
        "logs/app.log",
        level="INFO",
        format=log_format,
        rotation="1 day",
        compression="zip",
        enqueue=True,
        backtrace=True,
        diagnose=True,
    )

    logging.basicConfig(
        handlers=[InterceptHandler()],
        level=logging.INFO,
    )
