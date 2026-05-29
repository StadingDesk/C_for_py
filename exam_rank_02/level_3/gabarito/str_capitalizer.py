def capitalize(s):
    res = ""
    prev_alnum = False
    for c in s:
        if c.isalpha() and not prev_alnum:
            res += c.upper()
        elif c.isalpha():
            res += c.lower()
        else:
            res += c
        prev_alnum = c.isalnum()
    return res
