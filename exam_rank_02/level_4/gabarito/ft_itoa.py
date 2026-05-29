def ft_itoa(n):
    if n == 0:
        return "0"
    neg = n < 0
    n = abs(n)
    res = ""
    while n > 0:
        res = chr(ord("0") + n % 10) + res
        n //= 10
    if neg:
        res = "-" + res
    return res
