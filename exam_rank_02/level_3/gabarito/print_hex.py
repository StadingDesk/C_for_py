def to_hex(n):
    if n == 0:
        return "0"
    digits = "0123456789abcdef"
    res = ""
    while n > 0:
        res = digits[n % 16] + res
        n //= 16
    return res
