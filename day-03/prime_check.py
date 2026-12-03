"""Day 3: prime check — 素数判断.

判断一个整数是否为素数，并列出指定范围内的全部素数。
"""

import math


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, else False."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for d in range(3, int(math.isqrt(n)) + 1, 2):
        if n % d == 0:
            return False
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers up to and including limit."""
    return [n for n in range(2, limit + 1) if is_prime(n)]


# --- 自测 ---
assert is_prime(2) is True
assert is_prime(3) is True
assert is_prime(17) is True
assert is_prime(97) is True
assert is_prime(0) is False
assert is_prime(1) is False
assert is_prime(4) is False
assert is_prime(9) is False
assert is_prime(100) is False
assert is_prime(-7) is False
assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]
assert primes_up_to(2) == [2]
assert primes_up_to(1) == []

if __name__ == "__main__":
    print("primes up to 50:", primes_up_to(50))
    print("is 97 prime?", is_prime(97))
    print("All asserts passed.")
