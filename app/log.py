import logging
import sys


def setup_logging(level: int = logging.INFO) -> None:
    """
    Настраивает корневой логгер приложения.

    Формат: 2024-11-01 14:32:10 | INFO     | app.collector | Факт сохранён

    Args:
        level: уровень логирования (по умолчанию INFO).
    """
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        stream=sys.stdout,
    )


def get_logger(name: str) -> logging.Logger:
    """
    Возвращает логгер для модуля.

    Использование в каждом модуле:
        from app.log import get_logger
        logger = get_logger(__name__)

    Args:
        name: обычно передаётся __name__ — так в логах видно,
              из какого именно модуля пришло сообщение.
    """
    return logging.getLogger(name)
