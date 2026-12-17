"""Program 25: Find the maximum and minimum in a list without max() or min()."""


def find_max_min(numbers):
    """Return a tuple (maximum, minimum); raise ValueError for an empty list."""
    if not numbers:
        raise ValueError("Cannot find maximum and minimum of an empty list.")
    maximum = numbers[0]
    minimum = numbers[0]
    for value in numbers[1:]:
        if value > maximum:
            maximum = value
        if value < minimum:
            minimum = value
    return (maximum, minimum)


if __name__ == "__main__":
    nums = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
    print("Max and Min:", find_max_min(nums))
