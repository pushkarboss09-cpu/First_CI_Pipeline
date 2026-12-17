import importlib
import pytest

module = importlib.import_module("30_decimal_to_binary")
decimal_to_binary = module.decimal_to_binary


def test_positive_number():
    assert decimal_to_binary(10) == "1010"


def test_zero():
    assert decimal_to_binary(0) == "0"


def test_one_and_power_of_two():
    assert decimal_to_binary(1) == "1"
    assert decimal_to_binary(16) == "10000"


def test_negative_raises_value_error():
    with pytest.raises(ValueError):
        decimal_to_binary(-5)
