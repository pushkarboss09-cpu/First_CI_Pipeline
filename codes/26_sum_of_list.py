"""Program 26: Find the sum of elements in a list using a loop."""


def sum_of_list(numbers):
    """Return the sum of elements in numbers; return 0 for an empty list."""
    total = 0
    for num in numbers:
        total += num
    return total


if __name__ == "__main__":
    nums = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
    print("Sum:", sum_of_list(nums))
