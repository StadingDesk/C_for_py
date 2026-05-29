def ft_strcspn(s1, s2):
    c = 0
    for ch in s1:
        if ch in s2:
            break
        c += 1
    return c
