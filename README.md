# Лабораторная работа 5: Тестирование REST API (Postman и Python)

**Объект тестирования:** https://jsonplaceholder.typicode.com/

## Postman (ручное тестирование)

1. Импорт коллекции: **File → Import** → выбрать **postman/JSONPlaceholder - ЛР5.postman_collection.json**.
2. В коллекции три запроса с тестами на JavaScript:
   - **GET — получить пользователя** (GET /users/1): status 200, JSON, поля id/name/username/email, значения.
   - **POST — создать пользователя** (POST /users): status 201, в ответе id и переданные поля.
   - **PUT — обновить пользователя** (PUT /users/1): status 200, структура и обновлённые значения.
3. **Run collection** → Run → проанализировать результаты.

## Python (автотесты)

```bash
pip install -r requirements.txt
pytest tests/test_api_jsonplaceholder.py -v
```

Скрипт (requests + pytest) повторяет логику тестов из Postman: проверка status code, формата JSON, структуры и значений полей для GET, POST и PUT.
