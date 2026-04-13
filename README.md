# Cat Facts Collector

Собирает случайные факты о котах из [catfact.ninja](https://catfact.ninja/fact)
и сохраняет их в `facts.txt`.

## Структура проекта

```
cat_facts/
├── app/
│   ├── __init__.py     # пакет
│   ├── schemas.py      # Pydantic-модели
│   ├── fetcher.py      # HTTP-клиент с catfact.ninja
│   ├── storage.py      # запись/чтение facts.txt
│   ├── collector.py    # бизнес-логика 
│   └── api.py          # FastAPI-роуты
│   └── log.py          # кофигурация логгера
├── main.py             # CLI точка входа
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md 
├── .dockerignore
└── .gitignore
```


## Запуск

### Как скрипт (локально)

```bash
pip install -r requirements.txt

# Один раз — добавит факт в facts.txt
python main.py

# Повторный запуск — дописывает новый факт в конец файла
python main.py
```

### Как API-сервер

```bash
uvicorn app.api:app --reload
```

Открыть `http://localhost:8000/docs` — Swagger UI.

| Метод  | Путь             | Описание                        |
|--------|------------------|---------------------------------|
| POST   | /facts/collect   | Получить и сохранить новый факт |
| GET    | /facts           | Список всех сохранённых фактов  |

### Через Docker

```bash
# Запустить API-сервер
docker compose up api

# Запустить один раз как скрипт
docker compose run --rm collector
```

---

## facts.txt — формат

```
[2024-11-01 14:32:10] Cats sleep 12–16 hours a day.
[2024-11-01 14:35:22] A group of cats is called a clowder.
```
