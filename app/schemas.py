"""
schemas.py - Pydantic-модели для валидации данных.

Зачем: отделяем контракт данных от бизнес-логики.
Pydantic даёт автоматическую валидацию и сериализацию
без лишнего boilerplate-кода.
"""

from datetime import datetime
from pydantic import BaseModel, Field


class CatFactResponse(BaseModel):
    """Схема ответа от API catfact.ninja."""

    fact: str = Field(..., description="Текст факта о котах")
    length: int = Field(..., description="Длина факта в символах")


class SavedFact(BaseModel):
    """Схема сохранённого факта (с метаданными)."""

    fact: str
    fetched_at: datetime = Field(default_factory=datetime.now)

    def to_line(self) -> str:
        """Форматируем строку для записи в файл: [timestamp] текст."""
        ts = self.fetched_at.strftime("%Y-%m-%d %H:%M:%S")
        return f"[{ts}] {self.fact}"


class FactCollectResult(BaseModel):
    """Результат одной операции сбора факта - возвращается из API."""

    success: bool
    fact: str | None = None
    error: str | None = None
