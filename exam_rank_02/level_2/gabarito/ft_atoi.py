def ft_atoi(s):
    i = 0
    n = len(s)
    while i < n and s[i] in " \t\n\v\f\r":
        i += 1
    sign = 1
    if i < n and s[i] in "+-":
        if s[i] == "-":
            sign = -1
        i += 1
    res = 0
    while i < n and "0" <= s[i] <= "9":
        res = res * 10 + (ord(s[i]) - ord("0"))
        i += 1
    return sign * res
