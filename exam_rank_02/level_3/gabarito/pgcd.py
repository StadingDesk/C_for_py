def pgcd(a, b):
    a, b = abs(a), abs(b)
    if a == 0 or b == 0:
        return 0
    while b:
        a, b = b, a % b
    return a
