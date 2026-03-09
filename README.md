# Лабораторная работа 3: Автотесты (Selenium + pytest)

Страница логина и UI-автотесты на Python, Selenium WebDriver и pytest. Драйвер браузера подставляется автоматически через `webdriver-manager` — на любом ПК не нужна ручная установка ChromeDriver/GeckoDriver. На машине должен быть установлен **Chrome** или **Firefox** (тесты сначала пробуют Chrome, при отсутствии — Firefox).

## Окружение

- Python 3.8+
- pip
- Браузер: Chrome или Firefox (хотя бы один)

Установка зависимостей:

```bash
pip install -r requirements.txt
```

Устанавливаются: `selenium`, `webdriver-manager`, `pytest`, `Flask`.

## Запуск приложения (стенд)

В одном терминале:

```bash
python app.py
```

Страница логина: http://127.0.0.1:5000/login  
Учётные данные: **user** / **password**.

## Запуск автотестов

В другом терминале (приложение должно быть запущено):

```bash
pytest tests/ -v
```

- Запуск с видимым браузером (не headless): перед pytest задать переменную окружения  
  `set HEADLESS=0` (Windows) или `HEADLESS=0 pytest tests/ -v` (Linux/macOS).
- Указать другой URL стенда: `set LOGIN_APP_URL=http://localhost:8080` (или экспорт в Linux/macOS), затем запустить pytest.

## Что проверяют тесты

1. **test_open_login_page_and_close_browser** — инициализация браузера, открытие страницы логина, закрытие браузера.
2. **test_login_success_shows_logout** — ввод валидных логина/пароля, проверка появления элемента «Logout» (успешный вход).
3. **test_login_invalid_credentials_shows_error** — неверный пароль, проверка сообщения об ошибке.
