"""Program 30: Convert a decimal integer to binary without using bin()."""


def decimal_to_binary(number):
    """Convert non-negative integer number to a binary string using repeated division by 2."""
    if number < 0:
        raise ValueError("Negative numbers cannot be converted to binary.")
    if number == 0:
        return "0"
    digits = []
    n = number
    while n > 0:
        digits.append(str(n % 2))
        n //= 2
    digits.reverse()
    return "".join(digits)


if __name__ == "__main__":
    num = int(input("Enter a non-negative integer: "))
    print("Binary:", decimal_to_binary(num))
