"""
api.py - FastAPI-приложение с двумя эндпоинтами.
"""

from fastapi import FastAPI, HTTPException
from app.collector import collect_and_save_fact
from app.schemas import FactCollectResult
from app.storage import read_all_facts

from app.log import get_logger, setup_logging

logger = get_logger(__name__)
setup_logging()

app = FastAPI(
    title="Cat Facts Collector",
    description="Собирает случайные факты о котах и сохраняет их в файл",
    version="1.0.0",
)


@app.post("/facts/collect", response_model=FactCollectResult, status_code=201)
async def collect_fact():
    """
    Забирает один новый факт из catfact.ninja и сохраняет в facts.txt.

    - 201 Created - факт успешно получен и сохранён.
    - 502 Bad Gateway - внешний API недоступен или вернул ошибку.
    """
    result = await collect_and_save_fact()

    if not result.success:
        # 502: непредвиденная ошибка на уровне внешнего API
        logger.error("Не удалось получить факт: %s", result.error)
        raise HTTPException(status_code=502, detail=result.error)
    
    logger.info("Факт успешно сохранён: %s", result.fact)
    return result


@app.get("/facts", response_model=list[str])
async def get_all_facts():
    """
    Возвращает все факты, сохранённые в facts.txt.

    Если файла ещё нет - возвращает пустой список (не ошибку).
    """
    
    results = read_all_facts()
    logger.info("Факты успешно получены: количество фактов - %s", len(results))
    return results
