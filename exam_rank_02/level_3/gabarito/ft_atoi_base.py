def ft_atoi_base(s, base):
    digits = "0123456789abcdef"[:base]
    i = 0
    n = len(s)
    while i < n and s[i] in " \t\n\v\f\r":
        i += 1
    sign = 1
    while i < n and s[i] in "+-":
        if s[i] == "-":
            sign = -sign
        i += 1
    res = 0
    while i < n and s[i].lower() in digits:
        res = res * base + digits.index(s[i].lower())
        i += 1
    return sign * res
