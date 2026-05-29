def ft_strcmp(s1, s2):
    i = 0
    while i < len(s1) and i < len(s2):
        if s1[i] != s2[i]:
            return ord(s1[i]) - ord(s2[i])
        i += 1
    c1 = ord(s1[i]) if i < len(s1) else 0
    c2 = ord(s2[i]) if i < len(s2) else 0
    return c1 - c2
