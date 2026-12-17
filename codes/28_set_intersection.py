"""Program 28: Find the intersection of two sets."""


def set_intersection(first, second):
    """Return a set containing only elements present in both first and second."""
    result = set()
    for item in first:
        if item in second:
            result.add(item)
    return result


if __name__ == "__main__":
    s1 = set(input("Enter first set items separated by spaces: ").split())
    s2 = set(input("Enter second set items separated by spaces: ").split())
    print("Intersection:", set_intersection(s1, s2))
