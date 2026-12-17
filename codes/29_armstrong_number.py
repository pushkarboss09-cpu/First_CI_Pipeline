"""Program 29: Check whether a number is an Armstrong number."""


def is_armstrong(number):
    """Return True if number is an Armstrong number, False otherwise."""
    if number < 0:
        return False
    digits = str(number)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    return total == number


if __name__ == "__main__":
    num = int(input("Enter a number: "))
    print("Armstrong:", is_armstrong(num))
