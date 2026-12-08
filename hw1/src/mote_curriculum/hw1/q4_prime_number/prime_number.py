import math
def is_prime_number(n):
    assert isinstance(n, int), "Did you cast to int in Q4.2?"
    """Return whether given integer is a prime_number.

    >>> is_prime_number(9)
    False
    >>> is_prime_number(2011)
    True

    """
    # BEGIN QUESTION 4.1
    # print("testing")
    if n <= 1:
        return False
    if n == 2:
        return True
    else:
        for i in range(2, math.ceil(math.sqrt(n)) + 1):
            if (n % i == 0):
                return False
        return True
    # END QUESTION 4.1
