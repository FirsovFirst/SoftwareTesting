# ЛР 4: Контактная форма, автотесты

## Запуск приложения

```bash
pip install -r requirements.txt
python app.py
```

Контактная форма: http://127.0.0.1:5000/contact (корень / перенаправляет на /contact).

## Запуск тестов

Приложение должно быть запущено. В другом терминале:

```bash
pytest tests/test_contact_form.py -v
```

Окружение: Python 3.8+, Chrome или Firefox; драйвер через `webdriver-manager`.
