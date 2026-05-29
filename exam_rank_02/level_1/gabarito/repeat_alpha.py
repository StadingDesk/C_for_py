def repeat_alpha(s):
    res = ""
    for c in s:
        if c.isalpha():
            n = ord(c.lower()) - ord("a") + 1
            res += c * n
        else:
            res += c
    return res
