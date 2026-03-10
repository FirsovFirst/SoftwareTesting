# Лабораторная работа 8: Нагрузочное тестирование с k6

**Объект тестирования:** простое API (GET /api/health, GET /api/items) в составе Flask-приложения.

## Запуск API

```bash
pip install -r requirements.txt
python app.py
```

API доступен по адресу http://127.0.0.1:5000 (корень перенаправляет на контактную форму; для нагрузки используются /api/health и /api/items).

## k6: установка и запуск

- Установка: `winget install --id GrafanaLabs.k6`. После установки k6 оказывается в `C:\Program Files\k6\`, но эта папка может не попасть в PATH.
- **Если команда `k6` не находится:** добавьте в PATH вручную (Переменные среды → Path → Изменить → Добавить → `C:\Program Files\k6`) и перезапустите терминал. Либо используйте скрипт запуска без PATH (см. ниже).
- **Запуск через скрипт (без добавления k6 в PATH):**
  ```powershell
  .\k6\run_load_test.ps1
  ```
  По умолчанию: 10 VUs, 30 с. Другие параметры через переменные или аргументы:
  ```powershell
  $env:VUS=50; $env:DURATION="10s"; .\k6\run_load_test.ps1
  ```
- **Если `k6` уже в PATH:** `k6 run k6/load_test.js -e VUS=10 -e DURATION=30s` и `k6 run k6/load_test.js -e VUS=50 -e DURATION=10s`.

В выводе анализируются: количество запросов (http_reqs, reqs/s), время ответа (http_req_duration), процент ошибок (http_req_failed).
