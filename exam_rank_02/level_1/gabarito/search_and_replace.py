def search_and_replace(s, c1, c2):
    res = ""
    for c in s:
        res += c2 if c == c1 else c
    return res
