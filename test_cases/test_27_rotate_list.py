import importlib

module = importlib.import_module("27_rotate_list")
rotate_list = module.rotate_list


def test_rotate_right():
    assert rotate_list([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]


def test_rotate_k_larger_than_length():
    assert rotate_list([1, 2, 3, 4, 5], 7) == [4, 5, 1, 2, 3]


def test_rotate_negative_left():
    assert rotate_list([1, 2, 3, 4, 5], -1) == [2, 3, 4, 5, 1]


def test_empty_list():
    assert rotate_list([], 3) == []


def test_does_not_modify_original():
    original = [1, 2, 3, 4]
    rotated = rotate_list(original, 1)
    assert rotated == [4, 1, 2, 3]
    assert original == [1, 2, 3, 4]
