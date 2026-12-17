"""Program 27: Rotate a list by k positions."""


def rotate_list(items, k):
    """Return a new list rotated right by k positions (negative k rotates left)."""
    if not items:
        return []
    shift = k % len(items)
    if shift == 0:
        return list(items)
    return items[-shift:] + items[:-shift]


if __name__ == "__main__":
    raw = input("Enter items separated by spaces: ").split()
    steps = int(input("Enter k: "))
    print("Rotated:", rotate_list(raw, steps))
