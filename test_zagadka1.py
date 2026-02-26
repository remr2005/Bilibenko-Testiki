"""
Минимально достаточный набор тестов для zagadka1.
Функция: делит второй аргумент на первый; оба — int или float; при делителе 0 — ValueError.
"""
import pytest
from zagadka1 import xjzqwlmnvpxrkgofldstbhcyuaeiv as div_second_by_first


# --- Успешное деление ---

def test_divide_int_by_int_returns_float():
    """Второй на первый: 10/2 = 5.0."""
    assert div_second_by_first(2, 10) == 5.0


def test_divide_float_by_float():
    """Оба float: 1.0/2 = 0.5."""
    assert div_second_by_first(2, 1.0) == 0.5


def test_divide_mixed_int_float():
    """int и float в любом порядке — результат float."""
    assert div_second_by_first(4, 2) == 0.5
    assert div_second_by_first(0.5, 1) == 2.0


# --- Делитель ноль ---

def test_divisor_zero_raises_value_error():
    """Первый аргумент 0 → ValueError с текстом «не ноль»."""
    with pytest.raises(ValueError, match="не ноль"):
        div_second_by_first(0, 10)


def test_divisor_zero_float_raises_value_error():
    """Первый аргумент 0.0 → тоже ValueError."""
    with pytest.raises(ValueError, match="не ноль"):
        div_second_by_first(0.0, 10)


# --- Неверный тип: только int/float ---

def test_first_arg_not_number_raises_type_error():
    """Первый аргумент не int/float → TypeError «только циферки»."""
    with pytest.raises(TypeError, match="только циферки"):
        div_second_by_first("2", 10)


def test_second_arg_not_number_raises_type_error():
    """Второй аргумент не int/float → TypeError «только циферки»."""
    with pytest.raises(TypeError, match="только циферки"):
        div_second_by_first(2, "10")


def test_bool_accepted_as_int():
    """В Python bool — подкласс int, поэтому текущая реализация принимает True/False как числа (True=1, False=0)."""
    assert div_second_by_first(True, 10) == 10.0
    assert div_second_by_first(2, True) == 0.5
