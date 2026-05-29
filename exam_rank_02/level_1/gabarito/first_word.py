def first_word(s):
    i = 0
    n = len(s)
    while i < n and s[i] in " \t":
        i += 1
    start = i
    while i < n and s[i] not in " \t":
        i += 1
    return s[start:i]
