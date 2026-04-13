"""
main.py - Точка входа для запуска в режиме скрипта.

Два способа использования:
  1. Скрипт:  python main.py
  2. API-сервер:    uvicorn app.api:app --reload

"""

import asyncio
import sys

from app.collector import collect_and_save_fact

from app.log import get_logger, setup_logging

logger = get_logger(__name__)
setup_logging()

async def main() -> None:
    """
    Запускает один цикл сбора: получить факт → сохранить → отчитаться.

    sys.exit(1) при ошибке позволяет внешним инструментам
    """
    result = await collect_and_save_fact()

    if result.success:
        logger.info("Факт успешно сохранён: %s", result.fact)
    else:
        logger.error("Не удалось сохранить факт: %s", result.error)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
