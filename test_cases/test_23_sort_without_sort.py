import importlib

module = importlib.import_module("23_sort_without_sort")
bubble_sort = module.bubble_sort


def test_unsorted_list():
    assert bubble_sort([5, 2, 9, 1]) == [1, 2, 5, 9]


def test_does_not_modify_original():
    original = [5, 2, 9, 1]
    sorted_list = bubble_sort(original)
    assert sorted_list == [1, 2, 5, 9]
    assert original == [5, 2, 9, 1]


def test_empty_and_single():
    assert bubble_sort([]) == []
    assert bubble_sort([7]) == [7]


def test_negative_and_duplicates():
    assert bubble_sort([-3, 4, -1, 4, 0]) == [-3, -1, 0, 4, 4]
