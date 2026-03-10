import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pytest
from calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


# ---------- add ----------
@pytest.mark.parametrize("a, b, expected", [
    (0, 0, 0),
    (1, 2, 3),
    (-1, 1, 0),
    (10, -3, 7),
    (2.5, 1.5, 4.0),
])
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == expected


# ---------- subtract ----------
@pytest.mark.parametrize("a, b, expected", [
    (5, 3, 2),
    (0, 0, 0),
    (1, 10, -9),
    (-2, -3, 1),
])
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == expected


# ---------- multiply ----------
@pytest.mark.parametrize("a, b, expected", [
    (0, 100, 0),
    (1, 5, 5),
    (3, 4, 12),
    (-2, 3, -6),
])
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == expected


# ---------- divide ----------
@pytest.mark.parametrize("a, b, expected", [
    (6, 2, 3.0),
    (5, 2, 2.5),
    (0, 5, 0.0),
    (-10, 2, -5.0),
])
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == expected


def test_divide_by_zero_raises_exception(calc):
    """При делении на ноль должно возникать исключение ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError) as exc_info:
        calc.divide(10, 0)
    assert "ноль" in str(exc_info.value).lower() or "zero" in str(exc_info.value).lower()


# ---------- is_prime_number ----------
@pytest.mark.parametrize("n, expected", [
    (0, False),
    (1, False),
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (6, False),
    (7, True),
    (9, False),
    (11, True),
    (17, True),
    (25, False),
])
def test_is_prime_number(calc, n, expected):
    assert calc.is_prime_number(n) == expected
