# Контрольная работа №4 (FastAPI)

Проект реализует задания из КР4:
- `9.1` миграции БД через Alembic для модели `Product`;
- `10.1` пользовательские исключения и обработчики ошибок;
- `10.2` валидация входных данных и кастомный ответ при ошибках валидации;
- `11.1` модульные тесты для функциональности и ошибок;
- `11.2` асинхронные тесты с `pytest-asyncio`, `httpx.AsyncClient` (`ASGITransport`) и `Faker`.

## Что сделано

1. FastAPI приложение в `app/main.py`:
- кастомные исключения `CustomExceptionA`, `CustomExceptionB`;
- единая модель ответа ошибки `ApiError`;
- обработчики `@app.exception_handler` для кастомных, HTTP и validation ошибок;
- endpoint `POST /validate-user` c Pydantic-валидацией (`username`, `age`, `email`, `password`, `phone`);
- endpoint'ы `/users` (`POST`, `GET`, `DELETE`) на in-memory хранилище.

2. Alembic миграции:
- `20260413_01` — создание таблицы `product` с полями `id`, `title`, `price`, `count`;
- `20260413_02` — добавление `description NOT NULL` с заполнением существующих строк.

3. Тесты:
- `tests/test_error_handling.py` — проверка кастомных ошибок и валидации;
- `tests/test_users_async.py` — async-тесты для всех 3 endpoint'ов пользователей;
- `tests/conftest.py` — `AsyncClient`, `Faker` и очистка состояния между тестами.

## Запуск в PyCharm (локально)

1. Откройте папку `kr4` как проект.
2. Создайте виртуальное окружение (PyCharm предложит автоматически).
3. Установите зависимости:
```bash
pip install -r requirements.txt
```
4. Скопируйте `.env.example` в `.env` при необходимости:
```bash
copy .env.example .env
```

## Миграции и данные (задание 9.1)

Полный сценарий, как в задании:

1. Применить первую миграцию:
```bash
alembic upgrade 20260413_01
```
2. Добавить 2 записи в `product`:
```bash
python scripts/seed_products.py
```
3. Применить вторую миграцию с `description NOT NULL`:
```bash
alembic upgrade head
```

Проверка структуры БД:
```bash
alembic current
```

## Запуск приложения

```bash
uvicorn app.main:app --reload
```

Документация Swagger:
- [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Как проверить основную функциональность

Примеры запросов:

1. Проверка кастомного исключения A:
```bash
curl "http://127.0.0.1:8000/error/a"
```
2. Проверка кастомного исключения B:
```bash
curl "http://127.0.0.1:8000/error/b/999"
```
3. Проверка валидации:
```bash
curl -X POST "http://127.0.0.1:8000/validate-user" ^
  -H "Content-Type: application/json" ^
  -d "{\"username\":\"user\",\"age\":17,\"email\":\"wrong\",\"password\":\"123\"}"
```
4. CRUD пользователя:
```bash
curl -X POST "http://127.0.0.1:8000/users" -H "Content-Type: application/json" -d "{\"username\":\"vasya\",\"age\":22}"
curl "http://127.0.0.1:8000/users/1"
curl -X DELETE "http://127.0.0.1:8000/users/1"
```

## Тестирование

```bash
pytest
```

Ожидаемо: все тесты должны завершиться со статусом `passed`.

