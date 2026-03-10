# Лабораторная работа 6: Модульные тесты (Unit Tests)

**Объект тестирования:** класс `Calculator` с методами `add`, `subtract`, `multiply`, `divide`, `is_prime_number`.

## Запуск тестов

```bash
pip install -r requirements.txt
pytest tests/test_calculator.py -v
```

Используются pytest, параметризация (`@pytest.mark.parametrize`) для разных наборов данных и проверка исключения `ZeroDivisionError` при вызове `divide(..., 0)`.
