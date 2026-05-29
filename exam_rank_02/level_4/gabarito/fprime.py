def fprime(n):
    if n <= 1:
        return str(n)
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(str(d))
            n //= d
        d += 1
    if n > 1:
        factors.append(str(n))
    return "*".join(factors)
