"""Program 22: Check whether two strings are anagrams."""


def is_anagram(first, second):
    """Return True if first and second are anagrams, ignoring case and spaces."""
    clean_first = first.replace(" ", "").lower()
    clean_second = second.replace(" ", "").lower()
    if len(clean_first) != len(clean_second):
        return False

    counts = {}
    for ch in clean_first:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in clean_second:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True


if __name__ == "__main__":
    s1 = input("Enter first string: ")
    s2 = input("Enter second string: ")
    print("Anagram:", is_anagram(s1, s2))
