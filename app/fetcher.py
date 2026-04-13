"""
fetcher.py - Слой получения данных из внешнего API.
"""

import httpx
from app.schemas import CatFactResponse

CAT_FACT_URL = "https://catfact.ninja/fact"
REQUEST_TIMEOUT = 5.0


async def fetch_cat_fact() -> CatFactResponse:
    """
    Делает GET-запрос к catfact.ninja и возвращает распарсенный факт.

    Returns:
        CatFactResponse - валидированная модель с фактом.

    Raises:
        httpx.RequestError - проблемы сети.
        httpx.HTTPStatusError - сервер вернул 4xx/5xx.
        ValueError - ответ пришёл, но JSON не соответствует схеме.
    """
    async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
        response = await client.get(CAT_FACT_URL)
        response.raise_for_status()

    return CatFactResponse.model_validate(response.json())
