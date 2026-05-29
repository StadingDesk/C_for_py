def union(s1, s2):
    res = ""
    for c in s1 + s2:
        if c not in res:
            res += c
    return res
