def ft_split(s):
    words = []
    i = 0
    n = len(s)
    seps = " \t\n"
    while i < n:
        while i < n and s[i] in seps:
            i += 1
        start = i
        while i < n and s[i] not in seps:
            i += 1
        if i > start:
            words.append(s[start:i])
    return words
