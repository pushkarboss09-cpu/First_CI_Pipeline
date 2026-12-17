"""Program 23: Sort a list in ascending order without using sort() or sorted()."""


def bubble_sort(numbers):
    """Return a new sorted list using Bubble Sort without modifying numbers."""
    result = list(numbers)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


if __name__ == "__main__":
    raw = input("Enter numbers separated by spaces: ")
    nums = [int(x) for x in raw.split()]
    print("Sorted:", bubble_sort(nums))
