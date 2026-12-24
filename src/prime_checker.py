
def is_prime(number: int) -> bool:
    """
    Check whether an integer is a prime number.

    A prime number is greater than 1 and has exactly
    two positive divisors: 1 and itself.
    """

    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("Input must be an integer.")

    if number <= 1:
        return False

    if number == 2:
        return True

    if number % 2 == 0:
        return False

    for divisor in range(3, int(number ** 0.5) + 1, 2):
        if number % divisor == 0:
            return False

    return True
