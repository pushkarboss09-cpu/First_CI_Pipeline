import importlib

module = importlib.import_module("29_armstrong_number")
is_armstrong = module.is_armstrong


def test_armstrong_three_digit():
    assert is_armstrong(153) is True


def test_not_armstrong():
    assert is_armstrong(123) is False


def test_single_digit_and_zero():
    assert is_armstrong(0) is True
    assert is_armstrong(9) is True


def test_armstrong_four_digit():
    assert is_armstrong(9474) is True


def test_negative_number():
    assert is_armstrong(-153) is False
