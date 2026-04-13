"""
storage.py - Слой хранения: запись фактов в файл.
"""

from pathlib import Path
from app.schemas import SavedFact

# Путь к файлу
FACTS_FILE = Path("facts.txt")


def append_fact(fact: SavedFact) -> None:
    """
    Добавляет факт в конец файла facts.txt.

    Режим "a" (append):
    - Если файл не существует - создаёт его автоматически.
    - Если существует - дописывает в конец, старые строки не трогает.
    - encoding="utf-8" явно указывает кодировку.

    Args:
        fact: SavedFact - модель с текстом и временем получения.
    """
    with FACTS_FILE.open(mode="a", encoding="utf-8") as f:
        f.write(fact.to_line() + "\n")


def read_all_facts() -> list[str]:
    """
    Читает все сохранённые факты из файла.

    Returns:
        Список строк (каждая - один факт с временной меткой).
        Пустой список, если файл ещё не существует.
    """
    if not FACTS_FILE.exists():
        return []

    with FACTS_FILE.open(encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]
