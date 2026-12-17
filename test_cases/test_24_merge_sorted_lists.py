import importlib

module = importlib.import_module("24_merge_sorted_lists")
merge_sorted_lists = module.merge_sorted_lists


def test_merge_normal():
    assert merge_sorted_lists([1, 3, 5], [2, 4]) == [1, 2, 3, 4, 5]


def test_merge_with_empty():
    assert merge_sorted_lists([], [1, 2]) == [1, 2]
    assert merge_sorted_lists([1, 2], []) == [1, 2]
    assert merge_sorted_lists([], []) == []


def test_merge_duplicates_and_negatives():
    assert merge_sorted_lists([-5, 0, 2], [-3, 2, 6]) == [-5, -3, 0, 2, 2, 6]


def test_merge_single_elements():
    assert merge_sorted_lists([10], [5]) == [5, 10]
