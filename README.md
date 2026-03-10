# Лабораторная работа 6: Модульные тесты (Unit Tests)

**Объект тестирования:** класс `Calculator` с методами `add`, `subtract`, `multiply`, `divide`, `is_prime_number`.

## Запуск тестов

```bash
pip install -r requirements.txt
pytest tests/test_calculator.py -v
```

Используются pytest, параметризация (`@pytest.mark.parametrize`) для разных наборов данных и проверка исключения `ZeroDivisionError` при вызове `divide(..., 0)`.

---

## Лабораторная работа 9: CI/CD (GitHub Actions)

В репозитории настроен workflow **.github/workflows/run-tests.yml**: при push в ветку `main`, `master`, `lab9` (и при pull request) на GitHub запускаются автотесты (pytest для тестов ЛР 6).

**Шаги:** создать публичный репозиторий на GitHub → загрузить код (в т.ч. папку `.github/workflows/`) → сделать push. Вкладка **Actions** на GitHub покажет запуск workflow; при успешном прохождении тестов — зелёная галочка. Чтобы добавить в CI другие тесты (например, API), в `run-tests.yml` в шаге «Run pytest» допишите нужные файлы: `pytest tests/test_calculator.py tests/test_api_jsonplaceholder.py -v --tb=short`.
