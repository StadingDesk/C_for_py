def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    a, b = abs(a), abs(b)
    if a == 0 or b == 0:
        return 0
    return a * b // _gcd(a, b)
