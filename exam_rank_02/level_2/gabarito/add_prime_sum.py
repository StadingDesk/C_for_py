def _is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def add_prime_sum(n):
    total = 0
    for p in range(2, n + 1):
        if _is_prime(p):
            total += p
    return total
