def last_word(s):
    i = len(s) - 1
    while i >= 0 and s[i] in " \t":
        i -= 1
    end = i + 1
    while i >= 0 and s[i] not in " \t":
        i -= 1
    return s[i + 1:end]
