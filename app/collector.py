"""
collector.py - Бизнес-логика.
"""
import httpx
from pydantic import ValidationError

from app.fetcher import fetch_cat_fact
from app.schemas import FactCollectResult, SavedFact
from app.storage import append_fact

from app.log import get_logger
logger = get_logger(__name__)


async def collect_and_save_fact() -> FactCollectResult:
    """
    Основная бизнес логика: парсим факт, сохраняем его и возвращаем.
    Ловим конкретные исключения, чтобы возвращать детализированный ответ с текстом ошибки.

    Returns:
        FactCollectResult с флагом success и фактом или сообщением об ошибке.
    """
    try:
        cat_fact_response = await fetch_cat_fact()
    except httpx.RequestError as e:
        # Сюда попадают: таймаут, нет интернета, DNS-ошибка
        logger.error("Ошибка сети: %s", e)
        return FactCollectResult(success=False, error=f"Ошибка сети: {e}")
    except httpx.HTTPStatusError as e:
        # Сервер ответил, но с кодом ошибки (4xx, 5xx)
        logger.error("API вернул ошибку: %s", e.response.status_code)
        return FactCollectResult(
            success=False,
            error=f"API вернул ошибку {e.response.status_code}",
        )
    except ValidationError as e:
        logger.error("Получен невалидный JSON: %s", e)
        # JSON пришёл, но структура не та, что ожидалась
        return FactCollectResult(success=False, error=f"Неожиданный формат ответа: {e}")

    saved = SavedFact(fact=cat_fact_response.fact)
    append_fact(saved)

    return FactCollectResult(success=True, fact=saved.fact)
